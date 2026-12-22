---
id: "HU-FIJ-310"
title: "Auditoría Cronológica de Movimientos en Modal LOG COTIZACIÓN (7 Columnas) de CONSULTA SISEGO"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETCONSULTACOTIZACIONIND"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/sisegos-consultar_cotizacion.md"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-044"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-FIJ-013"
  - "RN-FIJ-017"
status: "Validado_Funcional"
priority: "Medium"
last_updated: "2026-12-22"
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Signals)"
  backend: "Genesis / Spring Boot 3.3+ (Java 21 LTS)"
  database: "Amazon Aurora PostgreSQL 16.x"
---

# HU-FIJ-310 — Auditoría Cronológica de Movimientos en Modal LOG COTIZACIÓN (7 Columnas) de CONSULTA SISEGO

> **Estado:** `Validado_Funcional` | **Dominio:** `fija` (`cotizacion`) | **Épica:** `HL-133` | **Última Actualización:** 2026-12-22  
> **Flujo Origen:** [`FL-FIJ-RT-GETCONSULTACOTIZACIONIND`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/sisegos-consultar_cotizacion.md)  
> **Documentos Relacionados:** [HU-FIJ-310-funcional.md](HU-FIJ-310-funcional.md) | [HU-FIJ-310-tecnica.md](HU-FIJ-310-tecnica.md)

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor de Integratel (TDP — 8 perfiles SSOT de `CONSULTA SISEGO`) y Empresa Colaboradora (EECC — `TERRITORIO_INGENIERIA_CONTRATAS`),
* **Quiero:** Abrir desde la acción de historial/log de la columna `ACCIÓN` en `CONSULTA SISEGO` el modal de solo lectura titulado **`LOG COTIZACIÓN`** con sus **7 columnas exactas** (`CÓDIGO`, `ESTADO`, `USUARIO`, `FECHA`, `USUARIO EDITO`, `FECHA ANTERIOR` y `COMENTARIO`), control de cierre `X` en cabecera y botón inferior **`"Cerrar"`**, consultando en orden cronológico ascendente todos los hitos desde `SISEGO WEB` hasta el envío, confirmación/rechazo y respuesta final con generación de `ITEMPLAN`,
* **Para:** Auditar con precisión la línea de tiempo completa de cada expediente Sisego, verificar tiempos entre transiciones (`FECHA` vs. `FECHA ANTERIOR`), identificar actores participantes y revisar comentarios u observaciones sin abandonar la búsqueda activa.

---

## 2. Reglas de Negocio (RN)

* `RN-GLO-001` [Seguridad / Auditoría]: Exige sesión activa (`MSG-FIJ-851`) y scope autorizado (`fija:consulta_sisego:read` o `fija:admin:soporte` para TDP; `fija:eecc_consulta_sisego:read` para EECC). Los eventos del log son estrictamente inmutables y de solo lectura.
* `RN-FIJ-013` [Auditoría / Integración]: Expone secuencialmente en orden cronológico ascendente todos los movimientos desde la recepción inicial en `SISEGO WEB` (`SISEGO SOLICITA COTIZACIÓN`), envío EECC (`SE ENVIO COTIZACIÓN`), confirmaciones/rechazos del Gestor TDP y respuesta final de Web Smart (tolerando `ESTADO`, `USUARIO EDITO`, `FECHA ANTERIOR` o `COMENTARIO` vacíos en hitos específicos).
* `RN-FIJ-017` [Seguridad / ABAC]: En sesiones EECC (`custom:tipo_actor == "EECC"`), bloquea el acceso al log de códigos `CL` pertenecientes a otra empresa colaboradora (`HTTP 403 Forbidden`, `MSG-FIJ-852`).

---

## 3. Especificación Técnica (Perspectiva Desarrollador — SDD)

* **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS).
* **Seguridad / Permisos (OAuth2 + ABAC):**
  * Scopes requeridos: `SCOPE_fija:consulta_sisego:read`, `SCOPE_fija:admin:soporte` (TDP) o `SCOPE_fija:eecc_consulta_sisego:read` (EECC).
  * Claims evaluados (ABAC): `custom:segmento == "FIJA"`, `custom:tipo_actor` y `custom:eecc_id` (enforced contra IDOR en sesiones EECC).
* **Endpoint API (OpenAPI 3.0):**
  * `GET /api/v1/fija/cotizaciones-sisego/consulta/{codigoCl}/log` — Retorna la lista cronológica ascendente de los 7 campos (`codigo`, `estado`, `usuario`, `fecha`, `usuarioEdito`, `fechaAnterior`, `comentario`) desde Aurora Reader (`200 OK`, `400`, `401` `MSG-FIJ-851`, `403` `MSG-FIJ-852`, `404`, `500` `MSG-FIJ-856`).
* **Modelo Relacional (PostgreSQL Aurora DDL):** Tabla inmutable append-only `fija.log_cotizacion_ind` con índice compuesto `(codigo_cl, fecha_registro ASC)` y cruce de propiedad ABAC contra `fija.cotizacion_sisego(codigo_cl, id_empresa_colab)`.
* **Eventos Asíncronos (Amazon MSK):** Operación 100% de solo lectura; la bitácora se alimenta de los eventos del ciclo de vida de cotizaciones Sisego.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
# language: es
@HU-FIJ-310 @smoke @happy_path
Escenario: Visualización cronológica exitosa de los 7 campos en el modal LOG COTIZACIÓN
  Dado que un Gestor TDP o usuario EECC visualiza el registro "CL-387494" en "CONSULTA SISEGO"
  Cuando pulsa "btnVerLogCotizacion" en la columna "ACCIÓN"
  Entonces se abre "mdlLogCotizacion" titulado "LOG COTIZACIÓN" con las 7 columnas exactas ("CÓDIGO", "ESTADO", "USUARIO", "FECHA", "USUARIO EDITO", "FECHA ANTERIOR", "COMENTARIO")
  Y muestra los hitos en orden cronológico ascendente desde "SISEGO WEB" ("SISEGO SOLICITA COTIZACIÓN") hasta el envío y respuesta final junto con el cierre "X" y el botón "Cerrar".

@HU-FIJ-310 @negative @validation
Escenario: Notificación controlada cuando falla la recuperación del log cronológico
  Dado que ocurre una incidencia de comunicación al consultar el log de "CL-484223"
  Cuando el usuario pulsa "btnVerLogCotizacion"
  Entonces el sistema notifica "MSG-FIJ-856" sin bloquear ni limpiar la grilla principal.

@HU-FIJ-310 @negative @business_rule
Escenario: Bloqueo de consulta de log perteneciente a otra Empresa Colaboradora
  Dado que un usuario EECC intenta consultar el log de un código "CL" perteneciente a otra contrata
  Cuando el servidor valida "custom:eecc_id"
  Entonces rechaza la petición con HTTP 403 Forbidden y retorna "MSG-FIJ-852".

@HU-FIJ-310 @alternative @cancel
Escenario: Cierre del modal LOG COTIZACIÓN preservando los filtros de CONSULTA SISEGO
  Dado que el usuario tiene abierto "mdlLogCotizacion"
  Cuando acciona "btnCerrarLog" ("Cerrar") o "btnCerrarLogX" ("X")
  Entonces el modal se cierra sin ejecutar mutaciones y mantiene intactos los filtros y página vigente.
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA:** Consulta del log cronológico `< 150 ms` en `p95` sobre Amazon Aurora Reader Endpoint mediante índice `(codigo_cl, fecha_registro ASC)`.
* **Seguridad CoE:** Protección ABAC anti-IDOR validando `custom:eecc_id` contra `fija.cotizacion_sisego`; bitácora estrictamente *append-only* (sin operaciones `UPDATE`/`DELETE` expuestas); escape contra XSS en `COMENTARIO`; respuestas RFC 7807 (`application/problem+json`).
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend y frontend `>= 85%`.
* **DoR Checklist:** Borrador `HU-FIJ-310-input.md` contrastado con la evidencia visual real (`assets/Log cotización.png`), flujo `FL-FIJ-RT-GETCONSULTACOTIZACIONIND` aprobado, reglas `RN-GLO-001`, `RN-FIJ-013`, `RN-FIJ-017` y mensajes `MSG-FIJ-851`, `MSG-FIJ-852`, `MSG-FIJ-856` catalogados.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, contrato OpenAPI 3.0 validado, pruebas ABAC anti-IDOR ejecutadas, escaneo SonarQube/SAST sin vulnerabilidades críticas o altas (Quality Gate Passed) y PR aprobado por pares.
