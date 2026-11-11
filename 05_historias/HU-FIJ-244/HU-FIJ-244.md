---
id: HU-FIJ-244
title: "Auditoría y Trazabilidad de Itemplan en Modal de 2 Pestañas DETALLE IP y PLAN DE OBRA"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
shared_dependencies:
  - usuarios
prerequisites:
  - HU-FIJ-243
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-017
status: Validado_Funcional
priority: Medium
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / MatDialog / MatTabs)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  event_broker: "Amazon MSK (Apache Kafka)"
  object_storage: "AWS S3"
last_updated: 2026-11-11
---

# HU-FIJ-244 — Auditoría y Trazabilidad de Itemplan en Modal de 2 Pestañas DETALLE IP y PLAN DE OBRA

## 1. Historia de Usuario

### 1.1 Declaración Canónica
* **Como:** Operador de Empresa Colaboradora (EECC) o Gestor de Integratel (TDP) autorizado con Permiso DB ID 96 (`TERRITORIO_INGENIERIA_CONTRATAS`, `TERRITORIO_INGENIERIA_PIN_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `DESPLIEGUE_REDES_GESTOR`, `DESPLIEGUE_REDES_JEFE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE` o `TI_SOPORTE`).
* **Quiero:** Hacer clic en el botón con ícono de lupa ubicado en la columna "VER LOG" de la grilla principal de la Bandeja de Cotización (`/bandejaCotizacion`), desplegar la ventana modal interactiva titulada "ITEMPLAN: [CÓDIGO_ITEMPLAN]" estructurada estrictamente en dos pestañas ("DETALLE IP" y "PLAN DE OBRA"), e inspeccionar las fechas operativas clave de la obra y su bitácora histórica transaccional,
* **Para:** Auditar integralmente los antecedentes operativos del expediente, verificar el cumplimiento de plazos normativos contractuales y revisar observaciones técnicas emitidas en intervenciones previas sin perder el contexto de navegación de la grilla.

### 1.2 Alcance y Desacoplamiento (Modelo Jerárquico HL-133)
* **Macro-Proceso / Flujo Origen:** `FL-FIJ-RT-BANDEJACOTIZACION` ([bandeja_cotizacion_pin.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_cotizacion_pin.md)), Hito 9.2: Cotización de la Obra.
* **Dentro del Alcance:**
  * Invocación del modal mediante el botón interactivo con ícono de lupa (`btnVerLog`) en la columna "VER LOG" de cada fila de la grilla.
  * Despliegue de la ventana modal `mdlAuditoriaTrazabilidad` con cabecera dinámica `"ITEMPLAN: [CÓDIGO_ITEMPLAN]"` y backdrop bloqueante.
  * Agrupador de pestañas `tabGroupTrazabilidad` con exactamente dos pestañas operativas:
    * **Pestaña 1 ("DETALLE IP"):** Tablero de fechas críticas operativas de Planta Interna: Fecha de Creación (`lblFechaCreacion`), Fecha de Inicio (`lblFechaInicio`), Fecha Prevista de Ejecución (`lblFechaPrevEjec`), Fecha de Término (`lblFechaTermino`) y Fecha de Pre-Liquidación (`lblFechaPreLiquidacion`).
    * **Pestaña 2 ("PLAN DE OBRA"):** Grilla cronológica `tblLogPlanObra` con columnas Acción, Usuario, Fecha Registro y Observaciones proveniente de la bitácora histórica `log_planobra`.
  * Control de cierre `btnCerrarModalAuditoria` (ícono "x") en la esquina superior derecha del modal, garantizando retorno a la grilla sin alteración de filtros, página activa ni estado de búsqueda.
  * Seguridad por contrata (`RN-FIJ-017`): Validación estricta en backend que impide a una EECC consultar trazabilidad de un Itemplan que pertenezca a otra contrata.
* **Fuera del Alcance:**
  * Consulta o descarga de archivos de sustento técnico preliminar (gestionada en la columna inicial "Evidencia" de la grilla principal bajo `HU-FIJ-243`; el modal no contiene pestaña "EVIDENCIA").
  * Edición o alteración de registros históricos de bitácora (inmutabilidad transaccional bajo `RN-GLO-002`).
  * Registro y formulación de partidas presupuestales de Mano de Obra y Materiales (atendido en Detalle de Obra bajo `HU-FIJ-245`).

---

## 2. Reglas de Negocio Oficiales

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo | Mensaje Asociado |
|---|---|---|:---:|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y SoD | Acceso condicionado al Permiso DB ID 96 (`Bandeja Cotización PIN`) para roles EECC y TDP autorizados. Perfiles sin este permiso reciben código HTTP 403 Forbidden. | Seguridad / Bloqueante | `MSG-FIJ-722` / `MSG-FIJ-691` |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | La bitácora en la pestaña "PLAN DE OBRA" es estrictamente de solo lectura e inmutable, reflejando de forma fidedigna los eventos persistidos en `log_planobra`. | Auditoría Inmutable | — |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | El Itemplan solicitado debe existir como registro válido en el sistema y encontrarse activo en el flujo de Planta Interna. | Integridad de Entidad | `MSG-GLO-004` |
| `RN-FIJ-017` | Aislamiento Territorial y Seguridad por Contrata | Los usuarios pertenecientes a una Empresa Colaboradora (EECC) solo pueden consultar la trazabilidad y fechas de Itemplans formalmente asignados a su razón social (`eeccSession`). | Filtro de Seguridad | `MSG-FIJ-721` |

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:** Requiere scope OAuth2 `fija:cotizacion_pin:read` (Permiso DB ID `96`). Headers obligatorios: `Authorization: Bearer {jwt_token}`. Claims evaluados: `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`, `custom:eecc_id` (para validar pertinencia de contrata del expediente).
* **Endpoints API (OpenAPI 3.0 Contract):**
  * `GET /api/v1/fija/planta-interna/obras/{itemplan}/trazabilidad`: Retorna el tablero de fechas operativas de Planta Interna y la bitácora histórica transaccional del expediente.
    * *Path Param:* `itemplan` (String, formato regex `^[0-9]{2}-[0-9]{10}$`, ej. `26-9913427334`).
    * *Respuestas:*
      * `200 OK`: Retorna objeto JSON con colecciones `detalleIp` (fechas clave) y `planObra` (lista cronológica descendente de eventos `log_planobra`).
      * `400 Bad Request`: Formato de código Itemplan inválido.
      * `401 Unauthorized`: Token JWT expirado o inexistente (`MSG-FIJ-691`).
      * `403 Forbidden`: Usuario sin permiso DB 96 (`MSG-FIJ-722`) o infracción de aislamiento de contrata (`RN-FIJ-017` / `MSG-FIJ-721`).
      * `404 Not Found`: Itemplan no encontrado en base de datos.
      * `500 Internal Server Error`: Falla de conexión o consulta en base de datos Aurora PostgreSQL.
* **Modelo Relacional (Tablas SQL PostgreSQL):**
  * `fija.planobra`: Lectura de fechas operativas (`fecha_creacion`, `fecha_inicio`, `fecha_prev_ejec`, `fecha_termino`, `fecha_pre_liquidacion`, `id_empresa_colaboradora`).
  * `fija.log_planobra`: Lectura de bitácora transaccional (`id_log`, `itemplan`, `accion`, `usuario_accion`, `fecha_registro`, `observaciones`).
* **Eventos Asíncronos (Apache Kafka):**
  * Consulta de solo lectura (Query CQRS). No emite eventos Kafka en consumo habitual. Emite trazas de observabilidad en AWS CloudWatch y OpenTelemetry.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-FIJ-244 @smoke @happy_path
Escenario: Apertura exitosa del modal de auditoría desde el ícono de lupa en la columna "VER LOG"
  Dado que el usuario autenticado con scope "fija:cotizacion_pin:read" visualiza el Itemplan "26-9913427334" en la grilla principal
  Cuando hace clic en el botón con ícono de lupa en la columna "VER LOG"
  Entonces el sistema despliega la ventana modal "mdlAuditoriaTrazabilidad" con título "ITEMPLAN: 26-9913427334"
  Y presenta exactamente dos pestañas de navegación: "DETALLE IP" y "PLAN DE OBRA"
  Y no muestra ninguna pestaña de evidencias en el modal.

@HU-FIJ-244 @happy_path @tabs
Escenario: Navegación e inspección entre las pestañas "DETALLE IP" y "PLAN DE OBRA"
  Dado que el modal de auditoría está abierto para el Itemplan "26-9913427334"
  Cuando el usuario se ubica en la pestaña "DETALLE IP"
  Entonces visualiza las fechas de Creación ("2024-04-25"), Inicio ("2024-04-26"), Prev. Ejecución ("2024-05-26"), Término ("-") y Pre Liquidación ("-")
  Cuando hace clic en la pestaña "PLAN DE OBRA"
  Entonces visualiza la tabla "tblLogPlanObra" ordenada cronológicamente de forma descendente con las columnas Acción, Usuario, Fecha Registro y Observaciones.

@HU-FIJ-244 @happy_path @close
Escenario: Cierre del modal y preservación de filtros en la grilla principal
  Dado que el usuario completó la auditoría del Itemplan en el modal
  Cuando presiona el botón "x" de la esquina superior derecha
  Entonces el modal se cierra inmediatamente
  Y la pantalla retorna a la grilla principal conservando intactos los filtros aplicados, la página activa y el término de búsqueda rápida.

@HU-FIJ-244 @negative @security
Escenario: Bloqueo de acceso por aislamiento territorial de contrata (EECC)
  Dado que un operador de la contrata EECC "COBRA" con scope "fija:cotizacion_pin:read" intenta consultar la trazabilidad del Itemplan "26-9913427334" asignado a "DOMINION"
  When el sistema evalúa la pertenencia del expediente frente al claim "custom:eecc_id"
  Then responde con código HTTP 403 Forbidden
  And despliega el mensaje de seguridad oficial "MSG-FIJ-721".
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA:** Tiempo de respuesta del endpoint de consulta $< 200\text{ ms}$ en $p95$. Renderizado reactivo del modal $< 100\text{ ms}$ en Angular 18+.
* **NFR Concurrencia:** Soporte de 150 consultas concurrentes concurrentes sobre réplicas de lectura de Amazon Aurora PostgreSQL.
* **Cobertura TDD:** Cobertura de pruebas unitarias $\ge 85\%$ en backend (Spring Boot / MockMvc / Testcontainers) y frontend (Jasmine / Karma).
* **DoR Checklist:**
  - [x] Insumo de levantamiento avanzado formalizado (`HU-FIJ-244-input.md`).
  - [x] Flujo oficial referenciado (`FL-FIJ-RT-BANDEJACOTIZACION` en `bandeja_cotizacion_pin.md`).
  - [x] Reglas `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001` y `RN-FIJ-017` catalogadas en el SSOT de glosario.
  - [x] Wireframes conceptuales del modal con 2 pestañas validados contra evidencias reales (`Detalle IP.png`, `Plan de Obra.png`, `ver log (lupa).png`).
* **DoD Checklist:**
  - [x] Suite documental generada con status `Generated` (unificada, funcional, técnica y visores HTML interactivos).
  - [x] Escenarios BDD Gherkin exhaustivos para smoke, navegación de tabs, cierre y seguridad de aislamiento de contrata.
  - [x] Reglas Poka-Yoke verificadas (0 HTML tags en archivos .md, 0 tabs, sintaxis Mermaid blindada).
