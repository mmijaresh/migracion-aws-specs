---
id: "HU-FIJ-311"
title: "Descarga de Documentos Adjuntos ZIP y Vista de Pre-Diseño en Mapa OPTIMAL ROUTE en CONSULTA SISEGO"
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
  - "RN-FIJ-015"
  - "RN-FIJ-017"
status: "Validado_Funcional"
priority: "Medium"
last_updated: "2026-12-22"
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Signals)"
  backend: "Genesis / Spring Boot 3.3+ (Java 21 LTS)"
  database: "Amazon Aurora PostgreSQL 16.x"
  object_storage: "Amazon S3 (SSE-S3)"
---

# HU-FIJ-311 — Descarga de Documentos Adjuntos ZIP y Vista de Pre-Diseño en Mapa OPTIMAL ROUTE en CONSULTA SISEGO

> **Estado:** `Validado_Funcional` | **Dominio:** `fija` (`cotizacion`) | **Épica:** `HL-133` | **Última Actualización:** 2026-12-22  
> **Flujo Origen:** [`FL-FIJ-RT-GETCONSULTACOTIZACIONIND`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/sisegos-consultar_cotizacion.md)  
> **Documentos Relacionados:** [HU-FIJ-311-funcional.md](HU-FIJ-311-funcional.md) | [HU-FIJ-311-tecnica.md](HU-FIJ-311-tecnica.md)

---

## 1. Historia de Usuario (Perspectiva Product Owner)

* **Como:** Gestor de Integratel (TDP — 8 perfiles SSOT de `CONSULTA SISEGO`) y Empresa Colaboradora (EECC — `TERRITORIO_INGENIERIA_CONTRATAS`),
* **Quiero:** Accionar desde la columna `ACCIÓN` de `CONSULTA SISEGO`: (1) la descarga en un paquete comprimido **`.zip`** de los archivos adjuntos cargados en la cotización (`PERFIL`, `SISEGO COTIZADO` y `RUTAS (KMZ)`, habilitada únicamente en registros ya cotizados), y (2) la apertura de la vista cartográfica del simulador **`OPTIMAL ROUTE`** (`DATOS DEL PRE-DISEÑO`) con sus 8 campos superiores + botón `Buscar`, sus 4 indicadores de facilidad (`CÓDIGO FACILIDAD`, `TIPO`, `HILOS DISPONIBLES`, `UBICACIÓN DE CTO`), selector `Mapa`/`Satélite` y panel `CAPAS` con 4 capas geográficas (`SITIOS ARQUEOLÓGICOS`, `VÍAS METROPOLITANAS`, `DISTRITOS RESTRICTIVOS`, `ÁREAS NATURALES`),
* **Para:** Recuperar de forma íntegra los sustentos documentales históricos de cualquier cotización Sisego y disponer de acceso referencial al pre-diseño cartográfico y sus capas de restricción territorial sin alterar la búsqueda vigente.

---

## 2. Reglas de Negocio (RN)

* `RN-GLO-001` [Seguridad / Bloqueante]: Exige sesión activa (`MSG-FIJ-851`) y scope autorizado (`fija:consulta_sisego:read` / `fija:admin:soporte` para TDP; `fija:eecc_consulta_sisego:read` para EECC) tanto para descargar adjuntos `.zip` como para abrir la vista `OPTIMAL ROUTE`. Ambas operaciones son estrictamente de solo lectura.
* `RN-FIJ-015` [Integridad]: La descarga `.zip` entrega íntegros los archivos adjuntos de la cotización (`PERFIL`, `SISEGO COTIZADO` y `RUTAS (KMZ)`). Si un expediente carece de adjuntos disponibles, mantiene la grilla activa y despliega `MSG-FIJ-855`.
* `RN-FIJ-017` [Seguridad / ABAC]: En sesiones EECC (`custom:tipo_actor == "EECC"`), restringe tanto la descarga `.zip` como la consulta de pre-diseño exclusivamente a códigos `CL` asignados a su propia empresa colaboradora (`HTTP 403 Forbidden`, `MSG-FIJ-852`).

---

## 3. Especificación Técnica (Perspectiva Desarrollador — SDD)

* **Microservicio Target:** `ms-fija-cotizacion` (Genesis / Spring Boot 3.3+ / Java 21 LTS).
* **Seguridad / Permisos (OAuth2 + ABAC):**
  * Scopes requeridos: `SCOPE_fija:consulta_sisego:read`, `SCOPE_fija:admin:soporte` (TDP) o `SCOPE_fija:eecc_consulta_sisego:read` (EECC).
  * Claims evaluados (ABAC): `custom:segmento == "FIJA"`, `custom:tipo_actor` y `custom:eecc_id` (validación anti-IDOR obligatoria en sesiones EECC).
* **Endpoints API (OpenAPI 3.0):**
  * `GET /api/v1/fija/cotizaciones-sisego/consulta/{codigoCl}/adjuntos-zip` — Valida propiedad ABAC y presencia de adjuntos en Amazon S3 (`SSE-S3`), generando un paquete `.zip` o Presigned URL efímera (`TTL 120 s`) con `PERFIL`, `SISEGO COTIZADO` y `RUTAS (KMZ)` (`200 OK`, `401` `MSG-FIJ-851`, `403` `MSG-FIJ-852`, `404` `MSG-FIJ-855`, `500` `MSG-FIJ-856`).
  * `GET /api/v1/fija/cotizaciones-sisego/consulta/{codigoCl}/prediseno` — Retorna los 8 campos superiores, los 4 indicadores de facilidad (`codigoFacilidad`, `tipo`, `hilosDisponibles`, `ubicacionCto`) y metadatos de capas geográficas para `OPTIMAL ROUTE` (`200 OK`, `401`, `403`, `404`, `500`).
* **Modelo Relacional y Almacenamiento:** Consulta `@Transactional(readOnly = true)` sobre `fija.cotizacion_sisego`, `fija.cotizacion_adjunto`, `fija.cotizacion_prediseno` en Aurora Reader + descarga segura desde bucket S3 `telecom-fija-evidencias-prod` cifrado SSE-S3.
* **Eventos Asíncronos (Amazon MSK):** Operación 100% de solo lectura; no emite eventos de mutación.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
# language: es
@HU-FIJ-311 @smoke @happy_path
Escenario: Descarga exitosa del paquete ZIP de adjuntos y apertura de vista OPTIMAL ROUTE con 4 capas
  Dado que un Gestor TDP o usuario EECC visualiza un registro cotizado en "CONSULTA SISEGO"
  Cuando pulsa "btnDescargarAdjuntos" en la columna "ACCIÓN"
  Entonces el sistema descarga un paquete ".zip" conteniendo "PERFIL", "SISEGO COTIZADO" y "RUTAS (KMZ)"
  Cuando pulsa "btnSimuladorOptimalRoute" ("Simulador de Cotización")
  Entonces se abre la vista "DATOS DEL PRE-DISEÑO" mostrando los 8 campos superiores, los 4 indicadores de facilidad y los 4 selectores de capas ("SITIOS ARQUEOLÓGICOS", "VÍAS METROPOLITANAS", "DISTRITOS RESTRICTIVOS", "ÁREAS NATURALES").

@HU-FIJ-311 @negative @validation
Escenario: Notificación controlada cuando no existen archivos adjuntos disponibles para descarga ZIP
  Dado que un registro no cuenta con archivos adjuntos cargados
  Cuando el usuario intenta invocar la descarga "btnDescargarAdjuntos"
  Entonces el sistema mantiene la grilla activa y despliega "MSG-FIJ-855": "No se encontraron archivos adjuntos disponibles para descargar en esta cotización."

@HU-FIJ-311 @negative @business_rule
Escenario: Bloqueo de descarga ZIP o apertura de pre-diseño perteneciente a otra Empresa Colaboradora
  Dado que un usuario EECC intenta descargar adjuntos o abrir "OPTIMAL ROUTE" para un código "CL" asignado a otra contrata
  Cuando el servidor valida "custom:eecc_id"
  Entonces rechaza la solicitud con HTTP 403 Forbidden y retorna "MSG-FIJ-852".

@HU-FIJ-311 @alternative @cancel
Escenario: Cierre de la vista OPTIMAL ROUTE preservando filtros y paginación en CONSULTA SISEGO
  Dado que el usuario abrió la vista "DATOS DEL PRE-DISEÑO" y activó capas geográficas
  Cuando cierra la vista y retorna a "CONSULTA SISEGO"
  Entonces la grilla principal conserva intactos sus filtros activos sin persistir cambios.
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA:** Emisión de Presigned URL / stream `.zip` `< 600 ms` en `p95` (S3 + Aurora Reader); carga de metadatos `OPTIMAL ROUTE` `< 250 ms` en `p95`.
* **Seguridad CoE:** Protección anti-IDOR obligatoria sobre `custom:eecc_id`; bucket S3 con *Block Public Access* y cifrado SSE-S3; URLs firmadas efímeras (TTL `120 s`); clave de API de Google Maps restringida por dominio (HTTP Referrer) y gestionada mediante AWS Secrets Manager / configuración segura; errores RFC 7807.
* **Cobertura TDD:** Cobertura de pruebas unitarias e integración backend y frontend `>= 85%`.
* **DoR Checklist:** Borrador `HU-FIJ-311-input.md` contrastado con las 2 evidencias visuales reales (`assets/`), flujo `FL-FIJ-RT-GETCONSULTACOTIZACIONIND` aprobado, reglas `RN-GLO-001`, `RN-FIJ-015`, `RN-FIJ-017` y mensajes `MSG-FIJ-851`, `MSG-FIJ-852`, `MSG-FIJ-855`, `MSG-FIJ-856` catalogados.
* **DoD Checklist:** Pruebas BDD automatizadas en verde, contrato OpenAPI 3.0 validado, pruebas ABAC anti-IDOR y de ausencia de adjuntos (`404 MSG-FIJ-855`) ejecutadas, escaneo SonarQube/SAST sin vulnerabilidades críticas o altas (Quality Gate Passed) y PR aprobado por pares.
