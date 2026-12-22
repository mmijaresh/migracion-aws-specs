---
id: "HU-FIJ-304"
title: "Descarga de Evidencias en ZIP Remitidas por EECC desde Columna EVIDENCIA en Validar Cotización Red"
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
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-VAL-04"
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

# HU-FIJ-304 — Descarga de Evidencias en ZIP Remitidas por EECC desde Columna EVIDENCIA en Validar Cotización Red

> **Estado:** `Validado_Funcional` | **Dominio:** `fija` (`cotizacion`) | **Épica:** `HL-133` | **Última Actualización:** 2026-12-22  
> **Flujo Origen:** [`FL-FIJ-RT-VALCOTI`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-validar_cotizacion_red.md)  
> **Documentos Relacionados:** [HU-FIJ-304-funcional.md](HU-FIJ-304-funcional.md) | [HU-FIJ-304-tecnica.md](HU-FIJ-304-tecnica.md)

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor de Integratel (TDP) con cualquiera de los 17 perfiles autorizados del módulo `VALIDAR COTIZACION` (15 perfiles operativos TDP, `TI_SOPORTE` y `SEGOPE_SOD_ANALISTA`; 0 perfiles EECC),
* **Quiero:** Accionar desde la primera columna (`EVIDENCIA` en TO-BE, sin encabezado en AS-IS) de la grilla `VALIDAR COTIZACION` el control de descarga documental (`btnVerEvidencia`) para **descargar en un archivo comprimido `.zip`** todos los archivos de sustento técnico-económico subidos por la Empresa Colaboradora (EECC), con validación previa controlada de disponibilidad en el repositorio documental,
* **Para:** Auditar íntegramente los sustentos remitidos por la EECC y contrastar su concordancia técnica y económica con los importes `MONTO MO` y `MONTO MAT` cotizados antes de aprobar (`HU-FIJ-305`), devolver (`HU-FIJ-306`) o rechazar (`HU-FIJ-307`) el expediente, sin perder los filtros ni la paginación vigentes en la grilla.

---

## 2. Reglas de Negocio (RN)

* `RN-GLO-001` [Seguridad / Bloqueante]: Acceso documental exclusivo para usuarios de Integratel (TDP) con sesión vigente, atributo `custom:tipo_actor == "TDP"`, `custom:segmento == "FIJA"` y scope autorizado (`fija:validar_cotizacion_red:write`, `fija:admin:soporte` o `fija:sod_validar_cotizacion:audit`). Ante sesión expirada retornar `MSG-FIJ-841`; ante intento de acceso EECC o sin permisos retornar `MSG-FIJ-842`.
* `RN-VAL-04` [Integridad / Negocio]: Expone el control documental `btnVerEvidencia` bajo la columna normalizada `EVIDENCIA` (TO-BE), verifica la disponibilidad física de los archivos remitidos por la EECC en el repositorio documental, empaqueta y transmite todos los sustentos en un único archivo `.zip` sin alterar el estado del expediente ni los filtros de la grilla, y ante ausencia excepcional despliega `MSG-FIJ-078` mediante notificación controlada (sin página de error `404` sin manejo).

---

## 3. Especificación Técnica (Perspectiva Desarrollador — SDD)

* **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS).
* **Seguridad / Permisos (OAuth2 + ABAC):**
  * Scopes requeridos: `SCOPE_fija:validar_cotizacion_red:write`, `SCOPE_fija:admin:soporte` o `SCOPE_fija:sod_validar_cotizacion:audit`.
  * Claims evaluados en servidor: `custom:segmento == "FIJA"` y `custom:tipo_actor == "TDP"` (bloqueo inmediato HTTP `403` con `MSG-FIJ-842` a cuentas `EECC`).
* **Endpoints API (OpenAPI 3.0):**
  * `GET /api/v1/fija/cotizaciones-red/validacion/{itemplan}/evidencia-zip` — Verifica disponibilidad en Amazon S3 (`HeadObject`) y empaqueta en streaming (`application/zip`) todos los sustentos del expediente (`200 OK`, `400 Bad Request`, `401 Unauthorized`, `403 Forbidden`, `404 Not Found`, `409 Conflict`, `500 Internal Server Error`).
  * `GET /api/v1/fija/cotizaciones-red/validacion/{itemplan}/evidencias/metadata` — Consulta de metadatos y disponibilidad documental previa (`200 OK`, `401`, `403`, `404`).
* **Modelo Relacional (PostgreSQL Aurora DDL):** Consulta en Aurora Reader sobre `fija.planobra`, `fija.cotizacion_red` y `fija.cotizacion_red_evidencia`; registro pasivo de auditoría de descarga en `fija.log_descarga_evidencia_cotizacion` y `fija.outbox_eventos` sobre Aurora Writer sin mutar el estado del `ItemPlan`.
* **Almacenamiento de Objetos (Amazon S3):** Bucket `telecom-fija-cotizaciones-{env}-us-east-1` (Block Public Access, cifrado `SSE-S3` `AES256`), claves bajo `cotizaciones-red/{yyyy}/{MM}/{itemplan}/{uuid}_{nombre_sanitizado}`.
* **Eventos Asíncronos (Amazon MSK):** Publica evento de auditoría `com.telecom.fija.cotizacion_red.evidencia_descargada` (CloudEvents v1.0) en el tópico `telecom.fija.cotizacion-red.evidencia-descargada.v1` vía *Transactional Outbox*, con DLT `telecom.fija.cotizacion-red.eventos.v1.dlt`.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
# language: es
@HU-FIJ-304 @smoke @happy_path
Escenario: Descarga exitosa en archivo ZIP de evidencias desde la columna EVIDENCIA
  Dado que un Gestor TDP visualiza un ItemPlan pendiente en "VALIDAR COTIZACION" cuyas evidencias existen en S3
  Cuando pulsa "btnVerEvidencia" en la columna "EVIDENCIA"
  Entonces el sistema valida la disponibilidad y descarga un archivo comprimido ".zip" con los archivos subidos por la EECC sin alterar los filtros activos ni el estado del ItemPlan.

@HU-FIJ-304 @negative @validation
Escenario: Notificación controlada cuando no existen archivos de evidencia disponibles en el repositorio
  Dado que un expediente carece de archivos físicos disponibles en el repositorio documental S3
  Cuando el Gestor TDP acciona "btnVerEvidencia"
  Entonces el sistema evita una página 404 sin manejo y despliega "MSG-FIJ-078": "El archivo de evidencia de cotización no se encuentra disponible en el servidor."

@HU-FIJ-304 @negative @business_rule
Escenario: Bloqueo de descarga documental para perfil EECC
  Dado que un usuario con "custom:tipo_actor" igual a "EECC" intenta consumir el endpoint de evidencias de validación
  Cuando el servidor evalúa el token OAuth2
  Entonces rechaza la petición con HTTP 403 Forbidden y retorna "MSG-FIJ-842".

@HU-FIJ-304 @alternative @cancel
Escenario: Preservación de filtros y paginación tras descargar o cancelar la descarga local del paquete ZIP
  Dado que el Gestor TDP aplicó filtros en "VALIDAR COTIZACION" y accionó "btnVerEvidencia"
  Cuando completa o cancela el guardado local del archivo ".zip" en el navegador
  Entonces la grilla conserva intactos los filtros, página y expediente seleccionado en estado pendiente.
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA:** Validación de metadatos y verificación `HeadObject` en S3 $< 300\text{ ms}$ en $p95$; inicio de descarga streaming (*Time To First Byte*) $< 1\text{ s}$ y empaquetado `.zip` de hasta `40 MB` $< 4\text{ s}$ con consumo de memoria acotado (streaming `ZipOutputStream`).
* **Seguridad CoE:** Enforcing ABAC exclusivo TDP en servidor (`custom:tipo_actor == "TDP"`), sanitización de rutas y entradas ZIP contra *Path Traversal* / *Zip Slip*, encabezados `X-Content-Type-Options: nosniff` y `Cache-Control: no-store`, errores estandarizados en RFC 7807 (`application/problem+json`).
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend y frontend $\ge 85\%$.
* **DoR Checklist:** Borrador `HU-FIJ-304-input.md` contrastado con evidencia visual real (`assets/Evidencia primera columna.png`), flujo `FL-FIJ-RT-VALCOTI` aprobado, reglas `RN-GLO-001` y `RN-VAL-04` y mensajes `MSG-FIJ-841`, `MSG-FIJ-842` y `MSG-FIJ-078` catalogados.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, contrato OpenAPI validado, verificación de integridad de archivo `.zip` descargado, escaneo SonarQube/SAST sin vulnerabilidades críticas o altas (Quality Gate Passed) y PR aprobado por pares.
