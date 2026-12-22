---
id: "HU-FIJ-299"
title: "Descarga de Evidencias en ZIP por Estado y Auditoría en Modal Historial de Acciones de Consulta Cotización de Red"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-BANDEJACOTIZACIONRED"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-consulta_cotizacion_red.md"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-039"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-015"
  - "RN-FIJ-016"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-22"
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Signals)"
  backend: "Genesis / Spring Boot 3.3+ (Java 21 LTS)"
  database: "Amazon Aurora PostgreSQL 16.x"
  event_broker: "Amazon MSK (Apache Kafka)"
  object_storage: "AWS S3"
---

# HU-FIJ-299 — Descarga de Evidencias en ZIP por Estado y Auditoría en Modal Historial de Acciones de Consulta Cotización de Red

> **Estado:** `Validado_Funcional` | **Dominio:** `fija` (`cotizacion`) | **Épica:** `HL-133` | **Última Actualización:** 2026-12-22  
> **Flujo Origen:** [`FL-FIJ-RT-BANDEJACOTIZACIONRED`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-consulta_cotizacion_red.md)  
> **Documentos Relacionados:** [HU-FIJ-299-funcional.md](HU-FIJ-299-funcional.md) | [HU-FIJ-299-tecnica.md](HU-FIJ-299-tecnica.md)

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor de Integratel (TDP — `DESPLIEGUE_APAGADOS_GESTOR`, `TERRITORIO_INGENIERIA_SISEGOS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `OYM_CENTROLIMA_GESTOR`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) con alcance transversal, o Empresa Colaboradora (EECC — `TERRITORIO_INGENIERIA_CONTRATAS`) con alcance acotado a su propia contrata,
* **Quiero:** Accionar desde la columna `ACCIONES` de la grilla de `BANDEJA CONSULTA COTIZACION DE RED` (`HU-FIJ-039`): (1) la **descarga en un archivo comprimido `.zip`** de las evidencias y sustentos de cotización subidos por la EECC únicamente en los estados a partir de `COTIZADO` (`COTIZADO`, `PDT. VALIDAR`, `APROBADO`, `DEVUELTO`, `CANCELAR COTIZACION`) con verificación controlada de disponibilidad en Amazon S3, y (2) el modal de solo lectura **`Historial de acciones`** disponible en todos los estados (incluido `PDT. COTIZAR`) con sus 4 columnas exactas (`FECHA`, `USUARIO`, `ACCION` / `ACCIÓN`, `COMENTARIO`) ordenadas cronológicamente del movimiento más reciente al más antiguo y control de cierre `X`,
* **Para:** Auditar íntegramente los archivos de sustento cargados por la EECC mediante descarga directa en `.zip` y consultar la línea de tiempo inmutable de derivaciones, actualizaciones de monto, envíos, devoluciones (rollback), aprobaciones y rechazos de cada ItemPlan sin alterar el estado de la obra ni los filtros activos de la bandeja.

---

## 2. Reglas de Negocio (RN)

* `RN-GLO-001` [Seguridad / Bloqueante]: El acceso dual de solo lectura exige sesión autenticada y scope vigente (`fija:consulta_cotizacion_red:read` o `fija:admin:soporte` para perfiles TDP; `fija:eecc_consulta_cotizacion_red:read` para EECC) tanto para descargar evidencias en `.zip` como para consultar la bitácora modal. En sesión caducada retornar `MSG-GLO-001`; sin permisos retornar `MSG-GLO-002`.
* `RN-GLO-002` [Auditoría]: El modal `Historial de acciones` (`mdlHistorialAcciones`) despliega todos los movimientos históricos del ItemPlan en modo estrictamente de solo lectura, ordenados de forma descendente por marca temporal (`FECHA` del evento más reciente al más antiguo). Ante fallo de recuperación mostrar `MSG-FIJ-076`.
* `RN-FIJ-015` [Integridad / Documental]: El control `btnVerEvidencia` se oculta en `PDT. COTIZAR` y se habilita exclusivamente desde `COTIZADO` en adelante (`COTIZADO`, `PDT. VALIDAR`, `APROBADO`, `DEVUELTO`, `CANCELAR COTIZACION`). En producción y TO-BE empaqueta y descarga en un archivo `.zip` los sustentos cargados por la EECC desde el repositorio documental S3; si excepcionalmente no existen archivos físicos disponibles, emite la notificación controlada `MSG-FIJ-078` sin exponer una página `404` sin manejo.
* `RN-FIJ-016` [Auditoría / Negocio]: Todo evento `DEVOLUCION DE COTIZACION` (rollback) o `RECHAZO DE COTIZACION` exhibe en la columna `COMENTARIO` del modal `Historial de acciones` el motivo íntegro registrado por el Gestor TDP, sin truncamiento.
* `RN-FIJ-017` [Seguridad]: Ni la descarga de evidencias `.zip` ni el modal `Historial de acciones` permiten edición, reemplazo, carga ni eliminación de datos o archivos desde esta bandeja.
* `RN-FIJ-018` [Seguridad / ABAC]: El backend valida obligatoriamente el atributo `custom:eecc_id` del token JWT contra la contrata propietaria del ItemPlan solicitado, bloqueando con HTTP `403` (`MSG-GLO-002`) cualquier intento de una EECC de descargar evidencias o consultar historiales de expedientes asignados a otra contrata.

---

## 3. Especificación Técnica (Perspectiva Desarrollador — SDD)

* **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS).
* **Seguridad / Permisos (OAuth2 + ABAC):**
  * Scopes requeridos: `SCOPE_fija:consulta_cotizacion_red:read` o `SCOPE_fija:admin:soporte` (TDP — 9 perfiles SSOT) y `SCOPE_fija:eecc_consulta_cotizacion_red:read` (EECC — `TERRITORIO_INGENIERIA_CONTRATAS`).
  * Claims evaluados: `custom:segmento == "FIJA"`, `custom:tipo_actor` (`TDP` | `EECC`) y `custom:eecc_id` (enforced en servidor contra ataques IDOR sobre el path parameter `{itemplan}`).
* **Endpoints API (OpenAPI 3.0):**
  * `GET /api/v1/fija/cotizaciones-red/{itemplan}/evidencia-zip` — Verifica estado `!= PDT. COTIZAR`, valida ABAC y existencia de objetos en S3, y transmite un paquete binario streaming `application/zip` con `Content-Disposition: attachment; filename="evidencias-cotizacion-{itemplan}.zip"` (`200 OK`, `401`, `403`, `404` con `MSG-FIJ-078`, `500`).
  * `GET /api/v1/fija/cotizaciones-red/{itemplan}/historial` — Retorna la bitácora cronológica inmutable ordenada por `fecha_accion DESC` con las 4 columnas (`fecha`, `usuario`, `accion`, `comentario`) (`200 OK`, `401`, `403`, `404`, `500` con `MSG-FIJ-076`).
* **Modelo Relacional (PostgreSQL Aurora DDL):** Tablas `fija.cotizacion_red`, `fija.log_cotizacion_red` y `fija.cotizacion_red_evidencia` (consultas `@Transactional(readOnly = true)` sobre Aurora Reader Endpoint) + repositorio documental Amazon S3 (`telecom-fija-cotizaciones-{env}-us-east-1`, cifrado SSE-S3).
* **Eventos Asíncronos (Amazon MSK):** Operación estrictamente de solo lectura que no publica eventos de mutación de estado; consume las proyecciones alimentadas por `telecom.fija.cotizacion-red.evidencia-cargada.v1`, `telecom.fija.cotizacion-red.enviada-validacion.v1` y `telecom.fija.cotizacion-red.dictaminada.v1` (con tópicos `.dlt`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
# language: es
@HU-FIJ-299 @smoke @happy_path
Escenario: Apertura exitosa del modal Historial de acciones ordenado descendentemente y descarga en ZIP de evidencias en COTIZADO
  Dado que un usuario EECC o Gestor TDP visualiza un ItemPlan en estado "COTIZADO" en "BANDEJA CONSULTA COTIZACION DE RED"
  Cuando pulsa "btnVerHistorial" en la columna "ACCIONES"
  Entonces se despliega "mdlHistorialAcciones" titulado "Historial de acciones" con botón de cierre "X" y las 4 columnas exactas ("FECHA", "USUARIO", "ACCIÓN", "COMENTARIO")
  Y muestra el movimiento más reciente en la primera fila superior
  Cuando pulsa "btnVerEvidencia" sobre el mismo registro cuyas evidencias existen en el repositorio documental
  Entonces el sistema empaqueta y descarga un archivo comprimido ".zip" con los archivos de evidencia subidos por la EECC.

@HU-FIJ-299 @negative @validation
Escenario: Manejo controlado cuando una cotización no posee archivos de evidencia disponibles en el repositorio documental
  Dado que un registro en estado "COTIZADO" tiene referencia documental pero los archivos no existen físicamente en el servidor S3
  Cuando el usuario acciona "btnVerEvidencia"
  Entonces el sistema intercepta la ausencia sin redirigir a una página 404 sin manejo
  Y muestra la notificación controlada "MSG-FIJ-078": "El archivo de evidencia de cotización no se encuentra disponible en el servidor."

@HU-FIJ-299 @negative @business_rule
Escenario: Ausencia de botón de evidencia en PDT. COTIZAR y bloqueo de acceso cruzado entre EECC
  Dado que existe un ItemPlan en estado "PDT. COTIZAR" en la grilla
  Entonces la columna "ACCIONES" muestra únicamente "btnVerHistorial" y oculta "btnVerEvidencia"
  Y si un usuario EECC intenta consultar el historial o evidencia de un ItemPlan perteneciente a otra contrata
  Entonces el backend rechaza la solicitud con HTTP 403 Forbidden y retorna "MSG-GLO-002".

@HU-FIJ-299 @alternative @cancel
Escenario: Cierre del modal Historial de acciones preservando la grilla principal
  Dado que el usuario tiene abierto "mdlHistorialAcciones" sobre una búsqueda previamente filtrada
  Cuando acciona el botón de cierre "X" ("btnCerrarHistorial")
  Entonces el modal se cierra sin ejecutar cambios en servidor
  Y la grilla principal conserva exactamente los mismos filtros y página activa.
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA:** Consulta del modal `Historial de acciones` $< 250\text{ ms}$ en $p95$ sobre Aurora Reader; empaquetado y streaming `.zip` desde S3 $< 2.5\text{ s}$ en $p95$ para paquetes de hasta 25 MB (sin carga completa en heap).
* **Seguridad CoE:** Enforcing ABAC de `custom:eecc_id` en servidor contra IDOR en ambos endpoints; prevención contra *Zip Slip* y *Path Traversal* al empaquetar claves S3; bucket S3 con *Block Public Access* y cifrado SSE-S3; errores estandarizados en RFC 7807 (`application/problem+json`).
* **Cobertura TDD:** Cobertura de pruebas unitarias backend y frontend $\ge 85\%$.
* **DoR Checklist:** Borrador contrastado con la evidencia visual real (`assets/Historial de acciones.png`), flujo `FL-FIJ-RT-BANDEJACOTIZACIONRED` aprobado, prerrequisitos `HU-USR-001` y `HU-FIJ-039` identificados, reglas `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-015`, `RN-FIJ-016`, `RN-FIJ-017`, `RN-FIJ-018` y mensajes `MSG-GLO-001`, `MSG-GLO-002`, `MSG-FIJ-076`, `MSG-FIJ-078` catalogados.
* **DoD Checklist:** Pruebas BDD automatizadas en verde (incluyendo verificación de streaming `.zip`, manejo controlado `MSG-FIJ-078` y bloqueo IDOR entre EECC), contrato OpenAPI validado, escaneo SonarQube/SAST sin vulnerabilidades críticas ni altas (Quality Gate Passed) y PR aprobado por pares.
