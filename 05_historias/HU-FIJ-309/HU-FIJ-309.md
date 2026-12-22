---
id: "HU-FIJ-309"
title: "Inspección de Ficha Técnica Ampliada en Modal DETALLE COTIZACIÓN (4 Secciones / 33 Campos con Datos Extra) en CONSULTA SISEGO"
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
  - "RN-FIJ-017"
status: "Validado_Funcional"
priority: "Medium"
last_updated: "2026-12-22"
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Signals)"
  backend: "Genesis / Spring Boot 3.3+ (Java 21 LTS)"
  database: "Amazon Aurora PostgreSQL 16.x"
---

# HU-FIJ-309 — Inspección de Ficha Técnica Ampliada en Modal DETALLE COTIZACIÓN (4 Secciones / 33 Campos con Datos Extra) en CONSULTA SISEGO

> **Estado:** `Validado_Funcional` | **Dominio:** `fija` (`cotizacion`) | **Épica:** `HL-133` | **Última Actualización:** 2026-12-22  
> **Flujo Origen:** [`FL-FIJ-RT-GETCONSULTACOTIZACIONIND`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/sisegos-consultar_cotizacion.md)  
> **Documentos Relacionados:** [HU-FIJ-309-funcional.md](HU-FIJ-309-funcional.md) | [HU-FIJ-309-tecnica.md](HU-FIJ-309-tecnica.md)

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor de Integratel (TDP — 8 perfiles SSOT de `CONSULTA SISEGO`) y Empresa Colaboradora (EECC — `TERRITORIO_INGENIERIA_CONTRATAS`),
* **Quiero:** Abrir desde el botón de detalle de la columna `ACCIÓN` en `CONSULTA SISEGO` el modal de solo lectura titulado **`DETALLE COTIZACIÓN`** estructurado en **4 secciones exactas (33 campos)**: `CENTRAL OTRO OPERADOR` (2 campos), `DATOS SISEGO` (10 campos), `DATOS FORMULARIO COTIZACIÓN` (17 campos) y la sección diferencial **`Datos Extra`** (4 campos: `Distancia Marcada`, `Usa vías metropolitanas`, `Enviado a la bandeja de la contrata`, `Detalles Tipo red de diseño`), con desplazamiento vertical interno y botón **`"Cerrar"`**,
* **Para:** Auditar de manera consolidada e inmutable todos los atributos técnicos, comerciales, de diseño y trazabilidad complementaria de cualquier cotización histórica de Sisego sin salir de la bandeja de consulta ni alterar sus filtros activos.

---

## 2. Reglas de Negocio (RN)

* `RN-GLO-001` [Seguridad / Integridad]: Exige sesión activa (`MSG-FIJ-851`) y scope autorizado (`fija:consulta_sisego:read` o `fija:admin:soporte` para TDP; `fija:eecc_consulta_sisego:read` para EECC). Los 33 campos distribuidos en 4 secciones se presentan estrictamente en solo lectura.
* `RN-FIJ-017` [Seguridad / ABAC]: En sesiones de Empresa Colaboradora (`custom:tipo_actor == "EECC"`), impide inspeccionar el detalle técnico de códigos `CL` asignados a otra contrata mediante validación obligatoria de `custom:eecc_id` en backend (`HTTP 403 Forbidden`, `MSG-FIJ-852`).

---

## 3. Especificación Técnica (Perspectiva Desarrollador — SDD)

* **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS).
* **Seguridad / Permisos (OAuth2 + ABAC):**
  * Scopes requeridos: `SCOPE_fija:consulta_sisego:read`, `SCOPE_fija:admin:soporte` (TDP — 8 perfiles) o `SCOPE_fija:eecc_consulta_sisego:read` (EECC — 1 perfil).
  * Claims evaluados (ABAC): `custom:segmento == "FIJA"`, `custom:tipo_actor` y `custom:eecc_id` (enforced cuando `custom:tipo_actor == "EECC"` para prevenir IDOR).
* **Endpoint API (OpenAPI 3.0):**
  * `GET /api/v1/fija/cotizaciones-sisego/consulta/{codigoCl}/detalle` — Retorna la ficha ampliada de 33 campos en 4 bloques JSON (`centralOtroOperador`, `datosSisego`, `datosFormularioCotizacion`, `datosExtra`) sobre Aurora Reader (`200 OK`, `401` `MSG-FIJ-851`, `403` `MSG-FIJ-852`, `404`, `500` `MSG-FIJ-856`).
* **Modelo Relacional (PostgreSQL Aurora DDL):** Consulta `@Transactional(readOnly = true)` sobre `fija.cotizacion_sisego`, `fija.cotizacion_analisis` y `fija.planobra` en Aurora Reader Endpoint, tolerando valores nulos en cotizaciones aún en `PDT COTIZACIÓN`.
* **Eventos Asíncronos (Amazon MSK):** Operación 100% de solo lectura; no publica eventos de mutación.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
# language: es
@HU-FIJ-309 @smoke @happy_path
Escenario: Visualización exitosa de las 4 secciones (33 campos con Datos Extra) en DETALLE COTIZACIÓN
  Dado que un Gestor TDP o usuario EECC visualiza el registro "CL-484223" en "CONSULTA SISEGO"
  Cuando pulsa "btnVerDetalleCotizacion" en la columna "ACCIÓN"
  Entonces se abre "mdlDetalleCotizacionAmpliado" en solo lectura con las 4 secciones ("CENTRAL OTRO OPERADOR", "DATOS SISEGO", "DATOS FORMULARIO COTIZACIÓN" y "Datos Extra")
  Y "Datos Extra" muestra "Distancia Marcada", "Usa vías metropolitanas", "Enviado a la bandeja de la contrata" y "Detalles Tipo red de diseño".

@HU-FIJ-309 @negative @validation
Escenario: Manejo controlado ante fallo de consulta del detalle técnico
  Dado que ocurre una incidencia de comunicación al solicitar el detalle del código "CL-484223"
  Cuando el usuario pulsa "btnVerDetalleCotizacion"
  Entonces el sistema notifica "MSG-FIJ-856" preservando intactos los filtros activos de la grilla.

@HU-FIJ-309 @negative @business_rule
Escenario: Bloqueo de lectura de detalle perteneciente a otra Empresa Colaboradora
  Dado que un usuario EECC intenta consultar el detalle de un código "CL" asignado a otra contrata
  Cuando el backend verifica "custom:eecc_id"
  Entonces rechaza la petición con HTTP 403 Forbidden y retorna "MSG-FIJ-852".

@HU-FIJ-309 @alternative @cancel
Escenario: Cierre del modal DETALLE COTIZACIÓN mediante Cerrar preservando la búsqueda activa
  Dado que el usuario tiene abierto "mdlDetalleCotizacionAmpliado"
  Cuando acciona "btnCerrarDetalle" ("Cerrar")
  Entonces el modal se cierra sin alteraciones manteniendo los 10 filtros y la página vigente de "CONSULTA SISEGO".
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA:** Tiempo de respuesta de consulta del detalle ampliado `< 200 ms` en `p95` sobre Amazon Aurora Reader Endpoint.
* **Seguridad CoE:** Prevención estricta de IDOR verificando pertenencia de `codigoCl` a `custom:eecc_id` en backend; sanitización de texto libre en `COMENTARIO` contra XSS; errores estandarizados en RFC 7807 (`application/problem+json`).
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend y frontend `>= 85%`.
* **DoR Checklist:** Borrador `HU-FIJ-309-input.md` contrastado con la evidencia visual real (`assets/Detalle cotización.png`), flujo `FL-FIJ-RT-GETCONSULTACOTIZACIONIND` aprobado, reglas `RN-GLO-001`, `RN-FIJ-017` y mensajes `MSG-FIJ-851`, `MSG-FIJ-852`, `MSG-FIJ-856` catalogados.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, contrato OpenAPI 3.0 validado, pruebas ABAC anti-IDOR ejecutadas, escaneo SonarQube/SAST sin vulnerabilidades críticas o altas (Quality Gate Passed) y PR aprobado por pares.
