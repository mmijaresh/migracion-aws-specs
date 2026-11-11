---
id: HU-FIJ-240
title: "Consulta, Filtrado y Auditoría Financiera de Cotizaciones PIN en Bandeja de Aprobación"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
shared_dependencies:
  - usuarios
prerequisites: []
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-011
  - RN-FIJ-015
  - RN-FIJ-017
status: Validado_Funcional
priority: High
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Signals / MatDialog)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
last_updated: 2026-11-11
---

# HU-FIJ-240 — Consulta, Filtrado y Auditoría Financiera de Cotizaciones PIN en Bandeja de Aprobación

## 1. Historia de Usuario

### 1.1 Declaración Canónica
* **Como:** Gestor de Integratel (TDP) autorizado (`TERRITORIO_INGENIERIA_PIN_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `DESPLIEGUE_REDES_GESTOR`, `MAYORISTA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `DESPLIEGUE_REDES_JEFE`, `CALIDAD_JEFE`, `CALIDAD_BUCLE_GESTOR`, `CALIDAD_BUCLE_GESTOR_APROBADOR`, `CALIDAD_SBEFLM_GESTOR`, `CALIDAD_SBEFLM_GESTOR_APROBADOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE` o `TI_SOPORTE`).
* **Quiero:** Acceder a la bandeja de aprobación de Planta Interna (`/aprobInterna`), delimitar los expedientes de cotización pendientes mediante 6 selectores relacionales (`SUB PROYECTO`, `EECC`, `ZONAL`, `MES PREVISTO EJECUCION`, `AREA`, `USUARIO`) y un buscador rápido en tiempo real, visualizar una grilla paginada de 13 columnas operativas con normalización del código de etapa de cotización/PTR a insignia descriptiva To-Be (`Pendiente de Validación` sobre Itemplans en estado canónico `DISEÑO`), e inspeccionar el desglose analítico de partidas en el modal interactivo "COTIZACIÓN" con cálculo verificado de Mano de Obra y Materiales.
* **Para:** Fiscalizar exhaustivamente los costos, baremos y metrados formulados por las contratas antes de emitir cualquier dictamen resolutivo, asegurando la consistencia tarifaria y previniendo desviaciones presupuestales en el Hito 9.3 de Planta Interna.

### 1.2 Alcance y Desacoplamiento (Modelo Jerárquico HL-133)
* **Macro-Proceso / Flujo Origen:** `FL-FIJ-RT-APROBINTERNA` ([bandeja_aprobacion_interna_pin.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_aprobacion_interna_pin.md)), Hito 9.3: Validación de Cotización.
* **Dentro del Alcance:**
  * Panel superior de 6 filtros multicriterio en disposición 2x3 con carga asíncrona reactiva.
  * Buscador interactivo en tiempo real (`txtBuscadorRapido`) con debounce de 300 ms y paginación fija configurable (`15 Registros`).
  * Grilla principal `tblCotizacionesPin` de 13 columnas operativas de solo lectura.
  * Normalización del código numérico de cotización/PTR (`01`, sobre Itemplan en estado canónico `DISEÑO` [`ID 2`]) a insignia descriptiva To-Be (`Pendiente de Validación`).
  * Modal emergente `mdlDetalleCotizacion` (acción botón "$") con 8 columnas analíticas y validación matemática de fórmulas:
    * $\text{COSTO MO} = \text{PRECIO} \times \text{BAREMO} \times \text{CANTIDAD}$
    * $\text{COSTO MAT} = \text{PRECIO KIT} \times \text{CANTIDAD}$
    * $\text{TOTAL} = \text{COSTO MO} + \text{COSTO MAT}$
  * Conciliación bidireccional entre la sumatoria de partidas del modal y los totales de la fila en la grilla.
  * Herramientas utilitarias: impresión tabular y exportación de datos a `.xlsx` y `.csv`.
* **Fuera del Alcance:**
  * Dictamen resolutivo de aprobación de cotización y disparo de Solicitud de Creación OC (atendido en `HU-FIJ-241`).
  * Dictamen resolutivo de rechazo directo (sin motivos ni comentarios) y devolución editable a bandeja de EECC (atendido en `HU-FIJ-242`).
  * Formulación o edición de partidas por la contratista (atendida en `HU-FIJ-245`).

---

## 2. Reglas de Negocio Oficiales

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo | Mensaje Asociado |
|---|---|---|:---:|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y SoD | Acceso reservado a los 14 perfiles técnicos TDP autorizados con Permiso DB ID 59. Prohibición absoluta a perfiles de contratas EECC (`127` y `107`). | Seguridad / Bloqueante | `MSG-FIJ-711` / `MSG-FIJ-692` |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | Las consultas de auditoría y descargas analíticas preservan estampa de acceso sin alterar el expediente. | Auditoría Pasiva | — |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | La grilla lista expedientes en estado de cotización pendiente de evaluación técnica. | Integridad de Datos | `MSG-GLO-004` |
| `RN-FIJ-011` | Flujo Directo de Planta Interna PIN | Las obras corresponden a recintos cerrados (centrales, salas técnicas, MDFs) sin requerimiento de licencias municipales en esta fase. | Dominio Operativo | — |
| `RN-FIJ-015` | Segmentación Estricta de Planta Interna | Todas las cotizaciones auditadas pertenecen unívocamente al ámbito técnico de Planta Interna (`idTipoPlanta = 2`). | Integridad de Segmento | — |
| `RN-FIJ-017` | Carácter Estrictamente Informativo | La bandeja y su modal operan como herramientas de solo lectura. Queda prohibida la edición de metrados o precios en esta vista. | Poka-Yoke de Interfaz | — |

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:** Requiere scope OAuth2 `fija:aprobacion_pin:read` (Permiso DB ID `59`). Headers obligatorios: `Authorization: Bearer {jwt_token}`. Claims evaluados: `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`, `custom:tipo_usuario == "INTERNO_TDP"`.
* **Endpoints API (OpenAPI 3.0 Contract):**
  * `GET /api/v1/fija/planta-interna/cotizaciones-pendientes`: Consulta paginada y filtrada multicriterio de órdenes de cotización.
    * *Query Params:* `idSubproyecto`, `idEmpresaColab`, `idZonal`, `mesPrevisto`, `area`, `idUsuario`, `search`, `page`, `size`.
    * *Respuestas:* `200 OK` (Page de cotizaciones), `401 Unauthorized` (`MSG-FIJ-691`), `403 Forbidden` (`MSG-FIJ-711`).
  * `GET /api/v1/fija/planta-interna/cotizaciones/{itemplan}/detalle`: Desglose analítico de partidas cotizadas para el modal "$".
    * *Path Param:* `itemplan` (alfanumérico de 10 dígitos, ej. `19-2520600013`).
    * *Respuestas:* `200 OK` (Lista de partidas con fórmulas verificadas), `404 Not Found` (Obra no existe).
  * `GET /api/v1/fija/planta-interna/cotizaciones/exportar`: Descarga estructurada de la consulta en `.xlsx` o `.csv`.
    * *Query Params:* Mismos filtros de consulta + `formato` (`XLSX` / `CSV`).
* **Modelo Relacional (Tablas SQL PostgreSQL):**
  * `planobra`: Maestro general de obras (campos `itemplan`, `idSubproyecto`, `idCentral`, `idZonal`, `idEmpresaColab`, `idEstadoPlan`, `fechaPrevEjec`).
  * `ptr_planta_interna`: Registro técnico de PTR (`codigo_ptr`, `itemplan`, `idArea`, `rango_ptr`, `estado_ptr`).
  * `detalle_ptr_cotizacion`: Detalle de partidas cotizadas (`id_detalle`, `codigo_ptr`, `id_partida`, `precio`, `baremo`, `cantidad`, `costo_mo`, `precio_kit`, `costo_mat`, `total_partida`).
  * `partida_baremo`: Catálogo maestro de actividades y baremos oficiales de Planta Interna.
* **Eventos Asíncronos (Apache Kafka):**
  * Tópico: `telecom.fija.planta_interna.auditoria.v1`
  * Evento: `com.telecom.fija.planta_interna.CotizacionAuditadaEvent` (emite payload de auditoría de consulta para trazabilidad CoE).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-FIJ-240 @smoke @happy_path
Escenario: Consulta y filtrado de cotizaciones con visualización de 13 columnas y badge To-Be
  Dado que el gestor de Integratel con scope "fija:aprobacion_pin:read" accede a "/aprobInterna"
  Cuando selecciona el Subproyecto "ADECUACIONES INDOOR/OUTDOOR" y la Zonal "ICA"
  Entonces el microservicio backend retorna las cotizaciones que cumplen ambos criterios
  Y renderiza la tabla "tblCotizacionesPin" estructurada en 13 columnas operativas con paginación de 15 registros
  Y la columna Estado muestra la insignia visual descriptiva "Pendiente de Validación" en reemplazo del ID numérico "01"
  Y los montos de "VALOR MAT", "VALOR MO" y "TOTAL" se presentan formateados en moneda nacional (PEN).

@HU-FIJ-240 @happy_path @modal_cotizacion
Escenario: Auditoría analítica de partidas y verificación matemática en modal "$"
  Dado que el gestor visualiza en la grilla el Itemplan "19-2520600013" con PTR "2019-25060013"
  Cuando hace clic en el botón "$" de la columna Acción
  Entonces el sistema abre el diálogo modal "mdlDetalleCotizacion" con el título "COTIZACIÓN"
  Y despliega la tabla "tblPartidasCotizacion" de 8 columnas con la partida "TECHNICAL SITE SURVEY RESIDENCIAL"
  Y valida que COSTO MO sea exactamente 129.57 (PRECIO 43.19 * BAREMO 3 * CANTIDAD 1)
  Y valida que COSTO MAT sea 0.00 (PRECIO KIT 0 * CANTIDAD 1)
  Y valida que TOTAL sea 129.57 (COSTO MO + COSTO MAT)
  Y al hacer clic en "btnCerrarModalDetalle" el diálogo se cierra preservando la grilla.

@HU-FIJ-240 @negative @security
Escenario: Denegación de acceso por política SoD a contrata colaboradora
  Dado que un usuario con perfil "TERRITORIO_INGENIERIA_CONTRATAS" intenta acceder a "/aprobInterna"
  Cuando el sistema evalúa sus credenciales y scopes
  Entonces deniega el acceso con error HTTP 403 Forbidden
  Y despliega la notificación de seguridad "MSG-FIJ-711" impidiendo la visualización de la bandeja.

@HU-FIJ-240 @alternative @export
Escenario: Exportación íntegra de registros filtrados a formato Excel y CSV
  Dado que el gestor mantiene un set de datos filtrado en la grilla
  Cuando presiona "btnExportarExcelCsv" y selecciona la opción Excel
  Entonces descarga el archivo ".xlsx" con las 13 columnas y formatos numéricos preservados
  Y cuando selecciona la opción CSV descarga el archivo ".csv" codificado en UTF-8.
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **Rendimiento y NFR SLA:** Tiempo de respuesta del endpoint de consulta $< 300\text{ ms}$ en $p95$ para cargas de hasta 100 cotizaciones por página. Apertura del modal de partidas $< 150\text{ ms}$.
* **Seguridad y Auditoría:** Autenticación mandatoria mediante token JWT RFC 7519 emitido por AWS Cognito. Registro de eventos de auditoría pasiva en CloudWatch sin persistencia de datos sensibles.
* **Cobertura TDD:** Cobertura de pruebas unitarias y de integración $\ge 85\%$ en Spring Boot 3 (`MockMvc`, `DataJpaTest`) y frontend Angular (`Karma`, `Jasmine`).
* **DoR (Definition of Ready):** Especificación funcional aprobada, catálogo de 14 roles RBAC consolidado, reglas de negocio catalogadas en `01_glosario/`, wireframes de pantalla y modal homologados con evidencias de producción.
* **DoD (Definition of Done):** Pruebas BDD automatizadas en verde, análisis estático SonarQube sin vulnerabilidades (Quality Gate Passed), contratos OpenAPI 3.0 validados, suite documental generada y aprobada.
