---
id: "HU-FIJ-297"
title: "Auditoría Técnica en Modal DETALLE COTIZACIÓN y Descarga de Evidencias ZIP en Confirmar Cotización"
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
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-015"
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

# HU-FIJ-297 — Auditoría Técnica en Modal DETALLE COTIZACIÓN y Descarga de Evidencias ZIP en Confirmar Cotización

> **Estado:** `Validado_Funcional` | **Dominio:** `fija` (`cotizacion`) | **Épica:** `HL-133` | **Última Actualización:** 2026-12-22  
> **Flujo Origen:** [`FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-bandeja_validacion_cotizacion_sisegos.md)  
> **Documentos Relacionados:** [HU-FIJ-297-funcional.md](HU-FIJ-297-funcional.md) | [HU-FIJ-297-tecnica.md](HU-FIJ-297-tecnica.md)

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor de Integratel (TDP — perfiles oficiales autorizados `TERRITORIO_INGENIERIA_SISEGOS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`),
* **Quiero:** Inspeccionar desde la columna `ACCIÓN` de la bandeja `CONFIRMAR COTIZACIÓN` el modal de solo lectura `"DETALLE COTIZACIÓN"` estructurado en sus 3 secciones exactas (`CENTRAL OTRO OPERADOR` con 2 campos, `DATOS SISEGO` con 10 campos y `DATOS FORMULARIO COTIZACIÓN` con 17 campos — 29 atributos totales) con botón `"Cerrar"`, así como descargar en un único archivo comprimido `.zip` todos los documentos adjuntos cargados por la Empresa Colaboradora (`PERFIL`, `SISEGO COTIZADO` y `RUTAS (KMZ)`),
* **Para:** Auditar de forma integral los parámetros técnicos, metrados de planta externa, declaraciones de permisos y sustentos documentales remitidos por la EECC antes de emitir el dictamen de confirmación hacia **Web Smart** (`sisego web`) o de rechazo con observación como rollback a `PDT COTIZACIÓN` (`HU-FIJ-298`).

---

## 2. Reglas de Negocio (RN)

* `RN-GLO-001` [Seguridad / Integridad]: El acceso al modal `DETALLE COTIZACIÓN` (`mdlDetalleCotizacion`) y a la descarga documental (`btnDescargarZip`) exige sesión autenticada vigente y scope autorizado de Gestor TDP (`fija:cotizacion_sisego:validate` o `fija:admin:soporte`). Los 29 atributos se renderizan estrictamente en modo solo lectura tolerando valores opcionales vacíos sin errores de interfaz. Ante sesión caducada retornar `MSG-FIJ-791`.
* `RN-GLO-002` [Seguridad / SoD — `SOD-FIJ-001`]: Exclusión mandatoria de perfiles de Empresas Colaboradoras (EECC). Ningún usuario con `custom:tipo_actor == "EECC"` puede invocar la consulta del detalle técnico ni la descarga del paquete `.zip` en `CONFIRMAR COTIZACIÓN`, devolviendo bloqueo inmediato `MSG-FIJ-792` (`HTTP 403 Forbidden`).
* `RN-FIJ-015` [Integridad / Negocio]: La descarga documental disparada desde `btnDescargarZip` debe empaquetar íntegramente en un único archivo comprimido `.zip` los 3 sustentos obligatorios cargados por la EECC (`PERFIL`, `SISEGO COTIZADO` y `RUTAS (KMZ)`). Si no existen archivos disponibles en el repositorio documental para la cotización seleccionada, el sistema notifica de manera controlada con `MSG-FIJ-855` sin interrumpir la operación de la grilla.

---

## 3. Especificación Técnica (Perspectiva Desarrollador — SDD)

* **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS).
* **Seguridad / Permisos (OAuth2 + ABAC SoD Exclusivo TDP):**
  * Scopes requeridos: `SCOPE_fija:cotizacion_sisego:validate` (6 perfiles de negocio TDP) o `SCOPE_fija:admin:soporte` (`TI_SOPORTE`).
  * Claims evaluados (ABAC): `custom:segmento == "FIJA"` y `custom:tipo_actor == "TDP"`. Exclusión explícita de `EECC` (`SOD-FIJ-001` → HTTP `403` con `MSG-FIJ-792`).
* **Endpoints API (OpenAPI 3.0):**
  * `GET /api/v1/fija/cotizaciones-sisego/validacion/{codigoCl}/detalle` — Consulta de los 29 atributos técnicos agrupados en 3 bloques (`centralOtroOperador`, `datosSisego`, `datosFormularioCotizacion`) (`200 OK`, `401`, `403`, `404`, `500`).
  * `GET /api/v1/fija/cotizaciones-sisego/validacion/{codigoCl}/adjuntos-zip` — Streaming `application/zip` (`adjuntos_{codigoCl}.zip`) con los 3 sustentos desde Amazon S3 (`200 OK`, `401`, `403`, `404` con `MSG-FIJ-855`, `500`).
* **Modelo Relacional (PostgreSQL Aurora Reader) y Object Storage (Amazon S3):**
  * Tablas consultadas (`@Transactional(readOnly = true)`): `fija.cotizacion_sisego`, `fija.cotizacion_sisego_ficha_tecnica`, `fija.cotizacion_sisego_detalle`, `fija.cotizacion_sisego_adjunto`, `fija.estacion_base`, `fija.central_mdf`.
  * Bucket Amazon S3: `telecom-fija-cotizaciones-<env>-us-east-1` (SSE-S3, acceso privado por IAM Role, verificación de objetos y empaquetado en streaming `ZipOutputStream` sin almacenamiento temporal en disco).
* **Eventos Asíncronos (Amazon MSK):** Operación estrictamente de lectura y auditoría; no publica eventos de mutación de estado. Consume indirectamente la proyección consolidada por `telecom.fija.cotizacion-sisego-enviada.v1` (`HU-FIJ-034`).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
# language: es
@HU-FIJ-297 @smoke @happy_path
Escenario: Visualización de los 29 campos en DETALLE COTIZACIÓN y descarga exitosa del paquete ZIP
  Dado que el Gestor TDP con scope "fija:cotizacion_sisego:validate" visualiza la cotización "CL-441180" en "CONFIRMAR COTIZACIÓN"
  Cuando pulsa "btnVerDetalle" en la columna "ACCIÓN"
  Entonces se abre "mdlDetalleCotizacion" en modo solo lectura con las 3 secciones exactas: "CENTRAL OTRO OPERADOR" (2 campos), "DATOS SISEGO" (10 campos) y "DATOS FORMULARIO COTIZACIÓN" (17 campos)
  Cuando pulsa "btnDescargarZip" en la columna "ACCIÓN"
  Entonces el sistema descarga un archivo comprimido ".zip" que contiene "PERFIL", "SISEGO COTIZADO" y "RUTAS (KMZ)".

@HU-FIJ-297 @negative @validation
Escenario: Notificación controlada cuando la cotización no posee archivos adjuntos disponibles para descarga ZIP
  Dado que el Gestor TDP selecciona una cotización cuyos archivos no están disponibles en el repositorio documental
  Cuando pulsa "btnDescargarZip"
  Entonces el sistema mantiene la grilla activa sin errores no controlados
  Y despliega el mensaje informativo "MSG-FIJ-855": "No se encontraron archivos adjuntos disponibles para descargar en esta cotización."

@HU-FIJ-297 @negative @business_rule
Escenario: Bloqueo de descarga documental y consulta de detalle para perfil EECC (SOD-FIJ-001)
  Dado que un usuario EECC intenta invocar directamente el endpoint de detalle o descarga ZIP de la bandeja de validación
  Cuando el servidor evalúa el token OAuth2 y el claim "custom:tipo_actor"
  Entonces rechaza la petición con HTTP 403 Forbidden y retorna "MSG-FIJ-792".

@HU-FIJ-297 @alternative @cancel
Escenario: Cierre del modal DETALLE COTIZACIÓN preservando filtros y paginación de la grilla
  Dado que el Gestor TDP tiene abierto "mdlDetalleCotizacion" sobre una grilla previamente filtrada
  Cuando pulsa el botón "Cerrar" ("btnCerrarDetalle")
  Entonces el modal se cierra sin ejecutar cambios en servidor
  Y la grilla mantiene exactamente los mismos filtros activos y la página actual.
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA:** Consulta de detalle de 29 campos $< 250\text{ ms}$ en $p95$ (Aurora Reader); inicio de transmisión streaming del paquete `.zip` (*Time-To-First-Byte*) $< 800\text{ ms}$ con consumo acotado de memoria (buffer de 8–64 KB, sin cargar adjuntos de hasta `120 MB` en heap).
* **Seguridad CoE:** Enforcing SoD exclusivo TDP (`SOD-FIJ-001`) en doble capa (Angular + Spring Security); sanitización de nombres de entrada ZIP contra *Zip-Slip* y *Path Traversal*; verificación de estado de escaneo antimalware (GuardDuty S3); errores RFC 7807 (`application/problem+json`).
* **Cobertura TDD:** Cobertura de pruebas unitarias backend y frontend $\ge 85\%$.
* **DoR Checklist:** Borrador contrastado con evidencia visual real (`assets/Detalle%20cotizaci%C3%B3n.png`), flujo `FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION` aprobado, reglas `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-015` y mensajes `MSG-FIJ-791`, `MSG-FIJ-792`, `MSG-FIJ-855` catalogados.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, contrato OpenAPI validado, pruebas de streaming ZIP y bloqueo SoD EECC exitosas, escaneo SonarQube/SAST sin vulnerabilidades críticas o altas (Quality Gate Passed) y PR aprobado por pares.
