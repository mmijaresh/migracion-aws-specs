---
id: "HU-FIJ-252"
title: "Consulta y Filtrado Exclusivo de Obras Pre-Liquidadas en Planta Interna"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
parent_flow: "FL-FIJ-RT-BANDEJAVALIDACION"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_validacion_pin.md"
parent_epic: "HL-133"
shared_dependencies:
  - usuarios
prerequisites: []
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-011"
legacy_reference:
  route: "/bandejaValidacion"
  permission_db_id: 99
  permission_name: "Bandeja Validación PIN"
  controller: "controllers/cf_plantaInterna/C_bandeja_validacion.php"
status: Generated
priority: High
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Angular Material)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "Amazon Aurora PostgreSQL Serverless v2"
  event_broker: "Apache Kafka (AWS MSK)"
last_updated: "2026-11-09"
---

# HU-FIJ-252 — Consulta y Filtrado Exclusivo de Obras Pre-Liquidadas en Planta Interna

## 1. Historia de Usuario (Perspectiva Product Owner)

### 1.1 Declaración Canónica
* **Como:** Gestor de Integratel (TDP) autorizado con Permiso DB ID 99 (`DESPLIEGUE_REDES_GESTOR`, `DESPLIEGUE_REDES_JEFE`, `TERRITORIO_INGENIERIA_GESTOR`, `CALIDAD_BUCLE_GESTOR`, `CALIDAD_BUCLE_GESTOR_APROBADOR`, `CALIDAD_SBEFLM_GESTOR`, `CALIDAD_SBEFLM_GESTOR_APROBADOR`, `CALIDAD_JEFE`, `DESPLIEGUE_SOPORTE` o `TI_SOPORTE`).
* **Quiero:** Acceder a la bandeja de validación de Planta Interna (`/bandejaValidacion`), delimitar expedientes mediante los filtros superiores de Itemplan y selectores de cabecera (`cboProyecto`, `cboSubproyecto`, `cboZonal`, `cboMesPrevisto`), y visualizar una grilla paginada de 13 columnas operativas con paginación de 15 registros por vista y columna ACCIÓN en cuadrícula 2x2, aplicando de forma estricta y obligatoria el filtrado exclusivo de obras en estado "Pre Liquidado" (ocultando automáticamente cualquier obra terminada).
* **Para:** Disponer de una cola de trabajo limpia, libre de ruidos visuales y enfocada en expedientes pendientes de auditoría técnica y económica, evitando dobles validaciones de obras concluidas y acelerando la resolución de dictámenes conforme al Hito 9.7 de Planta Interna.

### 1.2 Alcance y Desacoplamiento (Modelo Jerárquico HL-133)
* **Macro-Proceso / Flujo Origen:** `FL-FIJ-RT-BANDEJAVALIDACION` ([bandeja_validacion_pin.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_validacion_pin.md)), Capacidad 1: Consulta y Filtrado Exclusivo de Obras Pre-Liquidadas.
* **Dentro del Alcance:**
  * Cabecera con campo de texto exacto `txtItemplan` y selectores relacionales `cboProyecto`, `cboSubproyecto`, `cboZonal`, `cboMesPrevisto`, junto al botón de acción `btnFiltrar`.
  * Barra utilitaria superior con buscador dinámico en tiempo real `txtBuscadorRapido` (debounce 300 ms), selector de paginación fija `cboPaginacion` ("15 Registros" por defecto), botón pantalla completa `btnPantallaCompleta`, botón imprimir `btnImprimir`, y exportadores a Excel `btnExportarExcel` y CSV `btnExportarCsv`.
  * Grilla reactiva `tblValidacionPin` de 13 columnas operativas con renderizado de la columna ACCIÓN en cuadrícula 2x2 de íconos interactivos: (1) Ver Partidas / Auditoría `$`, (2) Evidencias / Carpeta, (3) Aprobar / Check, y (4) Rechazar / Tacho.
  * Enlace interactivo en texto rojo sobre el Itemplan (`lnkItemplanDetalle`) hacia la consola de Detalle de Obra (`/detalleIP?item=[ITEMPLAN]`).
  * Inyección forzada en capa backend del filtro mandatorio `idEstadoPlan = 5` (`Pre Liquidado`), excluyendo del set de datos cualquier obra en estado `Terminado` (`idEstadoPlan = 6`).
  * Exclusión estricta de usuarios de empresas colaboradoras (`TERRITORIO_INGENIERIA_CONTRATAS` [ID 127], `DESPLIEGUE_REDES_CONTRATAS` [ID 107]) bajo segregación de funciones (SoD - `RN-GLO-001`).
* **Fuera del Alcance:**
  * Despliegue de los modales de partidas y descarga de evidencias de sustento (cubierto formalmente en `HU-FIJ-253`).
  * Persistencia transaccional de la aprobación (pase a `Terminado` y solicitudes OC) o rechazo (reversión a `En Obra`) (cubierto formalmente en `HU-FIJ-254`).

---

## 2. Reglas de Negocio Oficiales

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo | Mensaje Asociado |
|---|---|---|:---:|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y Segregación de Roles (SoD) | Acceso restringido exclusivamente a perfiles TDP con Permiso DB ID 99 y scope `fija:validacion_pin:read`. Prohibición tajante a contratistas EECC (IDs 127 y 107). Si un usuario sin permiso o de EECC intenta ingresar, el sistema bloquea con `MSG-FIJ-754` o `MSG-FIJ-692`. Si el token expira, emite `MSG-FIJ-691`. | Seguridad / SoD | `MSG-FIJ-754` / `MSG-FIJ-692` / `MSG-FIJ-691` |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | Las consultas a la bandeja y filtros aplicados generan registro de auditoría pasiva (usuario, rol, IP, timestamp) sin alterar los estados transaccionales de las obras. | Trazabilidad | — |
| `RN-FIJ-001` | Filtrado Exclusivo de Obras Pre-Liquidadas (Regla To-Be) | La bandeja en arquitectura To-Be lista **exclusivamente obras en estado `Pre Liquidado` (`idEstadoPlan = 5`)**. Cualquier expediente en estado `Terminado` (`idEstadoPlan = 6`) queda automáticamente filtrado y oculto. Si no hay registros coincidentes, emite `MSG-FIJ-751`. | Calidad de Datos / Bloqueante | `MSG-FIJ-751` |
| `RN-FIJ-011` | Flujo Directo de Planta Interna PIN | Las obras catalogadas bajo Planta Interna (PIN) corresponden a intervenciones en salas técnicas sin impacto en vía pública ni requerimiento de licencias municipales; su validación concluye directamente en `Terminado` y activa el circuito de liquidación OC. | Dominio Operativo | — |

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad y Permisos (OAuth2 / ABAC):**
  * Scope JWT requerido: `fija:validacion_pin:read` (homologado con Permiso DB ID 99).
  * Perfiles autorizados: `DESPLIEGUE_REDES_GESTOR` (110), `DESPLIEGUE_REDES_JEFE` (119), `TERRITORIO_INGENIERIA_GESTOR` (145), `CALIDAD_BUCLE_GESTOR` (154), `CALIDAD_BUCLE_GESTOR_APROBADOR` (156), `CALIDAD_SBEFLM_GESTOR` (155), `CALIDAD_SBEFLM_GESTOR_APROBADOR` (157), `CALIDAD_JEFE` (158), `DESPLIEGUE_SOPORTE` (106), `TI_SOPORTE` (149).
  * Segregación SoD: Prohibición explícita evaluada por interceptor para perfiles de contrata (127 y 107), retornando HTTP 403 Forbidden.
* **Endpoints API (OpenAPI 3.0 Contract):**
  * `GET /api/v1/fija/planta-interna/validaciones/preliquidados`: Retorna la lista paginada de obras en estado `Pre Liquidado` aplicando obligatoriamente `idEstadoPlan = 5`, con soporte de filtros opcionales (`itemplan`, `idProyecto`, `idSubproyecto`, `idZonal`, `mesPrevisto`, `busquedaRapida`, `page`, `size`, `sort`).
  * `GET /api/v1/fija/planta-interna/validaciones/catalogos-filtros`: Retorna listas maestras activas para poblar los selectores superiores (`cboProyecto`, `cboSubproyecto`, `cboZonal`, `cboMesPrevisto`).
  * `GET /api/v1/fija/planta-interna/validaciones/preliquidados/exportar`: Genera y descarga el archivo consolidado en formato Excel (.xlsx) o CSV según el parámetro `formato`.
* **Modelo Relacional (DDL PostgreSQL Aurora Serverless v2):**
  * Tablas consultadas: `fija_planta_interna.planobra`, `fija_catalogo.proyecto`, `fija_catalogo.subproyecto`, `fija_catalogo.central`, `fija_catalogo.zonal`, `fija_catalogo.jefatura`, `fija_catalogo.empresa_colaboradora`, `fija_catalogo.estado_plan`.
  * Índices B-Tree optimizados: `idx_planobra_estado_pin` en `(id_estado_plan, id_tipo_planta)` parcial donde `id_estado_plan = 5`, y `idx_planobra_pin_filtros` en `(id_subproyecto, id_zonal, fecha_prev_inicio)`.
* **Eventos Asíncronos (Apache Kafka MSK):**
  * Tópico: `fija.planta_interna.validaciones.v1`
  * Evento: `com.telecom.fija.pin.validacion.bandeja_consultada` (registro de auditoría de consulta y exportación de datos).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-FIJ-252 @smoke @happy_path
Escenario: Filtrado exclusivo de obras en estado Pre-Liquidado (Regla To-Be)
  Dado que el Gestor de Integratel con scope "fija:validacion_pin:read" y Permiso DB ID 99 accede a "/bandejaValidacion"
  Cuando selecciona un Subproyecto en "cboSubproyecto" y presiona el botón "btnFiltrar"
  Entonces el microservicio backend consulta y devuelve únicamente expedientes en estado "Pre Liquidado" (idEstadoPlan = 5)
  Y la grilla oculta de forma automática cualquier obra que se encuentre en estado "Terminado"
  Y renderiza la tabla "tblValidacionPin" estructurada en 13 columnas con paginación de 15 registros por vista
  Y la columna ACCIÓN despliega la cuadrícula 2x2 de íconos operativos:
    | Fila 1 | Ícono "$" (Auditoría de Partidas PTR) | Ícono Carpeta (Evidencias) |
    | Fila 2 | Ícono Check (Aprobar)                 | Ícono Tacho (Rechazar)     |
  Y muestra el código de Itemplan en enlace de texto rojo ("lnkItemplanDetalle") hacia "/detalleIP".

@HU-FIJ-252 @negative @security
Escenario: Bloqueo de acceso para personal de contratas (SoD)
  Dado que un usuario con perfil de contrata "TERRITORIO_INGENIERIA_CONTRATAS" intenta ingresar a "/bandejaValidacion"
  Cuando el sistema evalúa sus credenciales y scopes
  Entonces deniega el acceso respondiendo HTTP 403 Forbidden bajo la regla RN-GLO-001
  Y muestra la alerta oficial de seguridad "MSG-FIJ-754": "Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel."

@HU-FIJ-252 @validation @empty_search
Escenario: Búsqueda sin coincidencias en estado Pre-Liquidado
  Dado que el Gestor ingresa un Itemplan inexistente en "txtItemplan" y presiona "btnFiltrar"
  Cuando el microservicio ejecuta la consulta con idEstadoPlan = 5
  Entonces la grilla oculta las filas de datos
  Y despliega el mensaje informativo "MSG-FIJ-751": "No se encontraron obras de Planta Interna en estado Pre-Liquidado con los filtros ingresados."

@HU-FIJ-252 @alternative @export
Escenario: Exportación de obras preliquidadas a Excel y CSV
  Dado que el gestor tiene una lista filtrada de obras preliquidadas en la grilla
  Cuando hace clic en "btnExportarExcel"
  Entonces descarga el archivo ".xlsx" con las 13 columnas y el formato numérico y de fechas íntegro
  Y al hacer clic en "btnExportarCsv" descarga el archivo delimitado por comas en codificación UTF-8.
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA:** Tiempo de respuesta de consulta de bandeja $< 300\text{ ms}$ en $p95$ para cargas de hasta 5,000 registros preliquidados concurrentes. Exportación de reporte $< 2\text{ s}$.
* **Cobertura TDD:** Cobertura de pruebas unitarias y de integración backend y frontend $\ge 85\%$.
* **DoR Checklist:**
  - [x] Reglas de negocio catalogadas (`RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-011`) y mensajes oficiales desduplicados (`MSG-FIJ-751`, `MSG-FIJ-754`).
  - [x] Nomenclatura de controles normalizada bajo estándar Java/.NET (`txtItemplan`, `cboProyecto`, `cboSubproyecto`, `cboZonal`, `cboMesPrevisto`, `btnFiltrar`, `tblValidacionPin`).
  - [x] Contratos OpenAPI 3.0 y modelo relacional PostgreSQL alineados a lineamientos de arquitectura Cloud Target.
* **DoD Checklist:**
  - [ ] Pruebas BDD automatizadas en verde (Cucumber / Cypress).
  - [ ] Inyección mandatoria de `idEstadoPlan = 5` validada con pruebas de regresión técnica.
  - [ ] Análisis SonarQube con 0 vulnerabilidades de seguridad (Quality Gate Passed).
  - [ ] PR aprobado por pares y validado funcionalmente por el Gestor de Integratel.
