---
id: HU-FIJ-246
title: "Consulta y Filtrado Multicriterio de PTRs Rechazadas en Planta Interna"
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
  - RN-FIJ-015
  - RN-FIJ-019
status: Validado_Funcional
priority: High
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Signals)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  event_broker: "Amazon MSK (Apache Kafka)"
  cache: "Amazon ElastiCache for Redis"
last_updated: 2026-11-11
---

# HU-FIJ-246 — Consulta y Filtrado Multicriterio de PTRs Rechazadas en Planta Interna

## 1. Historia de Usuario

### 1.1 Declaración Canónica
* **Como:** Gestor de Integratel (TDP) autorizado con perfil técnico oficial (`DESPLIEGUE_REDES_GESTOR` [ID 110], `DESPLIEGUE_REDES_JEFE` [ID 119], `DESPLIEGUE_SOPORTE` [ID 106]) y scope de seguridad `fija:po_rechazadas:read` (Permiso DB ID 103).
* **Quiero:** Acceder a la bandeja de PTRs rechazadas de Planta Interna (`/bandejaRechazados`), filtrar y segmentar la cola de órdenes desestimadas mediante una matriz superior de 6 selectores relacionales (organizados en 2 filas por 3 columnas) y un buscador dinámico reactivo, visualizando una grilla paginada de 12 columnas operativas limpias donde el código numérico crudo de estado `01` se normalice a una insignia visual legible (`RECHAZADA`), eliminando cualquier input en blanco residual de la columna de acción y disponiendo de accesos directos de valorización y edición.
* **Para:** Monitorear con exactitud técnica y financiera las peticiones de trabajo desestimadas de Planta Interna que requieren corrección de partidas y montos, garantizando una interfaz depurada, trazable y sin controles disfuncionales, previo al proceso de mantenimiento de partidas en `HU-FIJ-247`.

### 1.2 Alcance y Desacoplamiento (Modelo Jerárquico HL-133)
* **Macro-Proceso / Flujo Origen:** `FL-FIJ-RT-BANDEJARECHAZADOS` ([bandeja_po_rechazadas_pin.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_po_rechazadas_pin.md)).
* **Dentro del Alcance:**
  * Acceso seguro al módulo `/bandejaRechazados` validando RBAC/ABAC con scope `fija:po_rechazadas:read`.
  * Matriz superior de 6 selectores de filtrado relacional en cuadrícula 2x3: `SUB PROYECTO` (`cboSubproyecto`), `EECC` (`cboEmpresaColaboradora`), `ZONAL` (`cboZonal`), `MES PREVISTO EJECUCION` (`cboMesPrevisto`), `AREA` (`cboArea`: `MO_PIN` / `MAT_PIN`), y `USUARIO` (`cboUsuario`).
  * Buscador rápido reactivo en memoria (`txtBuscadorRapido`) con debounce de 300 ms sobre columnas clave (PTR, Itemplan, Subproyecto, EECC).
  * Barra de herramientas utilitarias: Selector de paginación (`cboPaginacion`: 15 registros por defecto, 30, 45, Todos), botón de vista de impresión (`btnImprimir`), botón de pantalla completa (`btnPantallaCompleta`) y exportación a archivos Excel (`btnExportarExcel`) y CSV UTF-8 (`btnExportarCsv`).
  * Grilla principal de 12 columnas operativas (`tblPtrsRechazadas`):
    1. `ACCIÓN`: Botón informativo de valorización `btnValorizacion` (ícono verde con signo de dólar) y botón de edición `btnEditarPtr` (ícono de lápiz para redirección a `HU-FIJ-247`), con erradicación total del campo de texto en blanco disfuncional legacy.
    2. `PTR`: Identificador alfanumérico unívoco de la orden desestimada (ej. `2019-25060013`).
    3. `ITEM PLAN`: Identificador del plan de obra de 10 dígitos (ej. `19-2520600013`).
    4. `SUB PROY`: Denominación del subproyecto técnico (ej. `ADECUACIONES INDOOR/OUTDOOR`, `VIDEO DIGITAL`).
    5. `ZONAL`: Demarcación zonal operativa (ej. `ICA`, `LIMA OESTE`).
    6. `EECC`: Razón social de la contratista asignada (ej. `LARI`, `COBRA`).
    7. `DES. AREA`: Clasificación técnica presupuestal (ej. `MO_PIN`).
    8. `FEC. PREVISTA`: Fecha de ejecución programada original (`YYYY-MM-DD`).
    9. `VALOR MAT`: Importe acumulado de materiales formateado en moneda nacional (`S/ #,##0.00`).
    10. `VALOR MO`: Importe acumulado de mano de obra formateado en moneda nacional (`S/ #,##0.00`).
    11. `TOTAL`: Importe consolidado ($\text{TOTAL} = \text{VALOR MAT} + \text{VALOR MO}$).
    12. `ESTADO`: Normalización visual donde el código de base de datos `01` se renderiza como insignia estilizada (`bdgEstadoPtr`) con texto legible `RECHAZADA`.
  * Estados de interfaz reactivos: Indicador de carga (`spnCargaRechazadas`) y banner de búsqueda sin coincidencias (`MSG-GLO-004`).
* **Fuera del Alcance:**
  * Modificación de partidas, adición de actividades o recálculo de costos (atendido en `HU-FIJ-247`).
  * Disparo de solicitudes de exceso y compuerta lógica de salvaguarda anti-orfandad en obras cerradas (atendido en `HU-FIJ-248`).
  * Creación o aprobación de órdenes de compra (OC) en SAP ERP.

---

## 2. Reglas de Negocio Oficiales

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo | Mensaje Asociado |
|---|---|---|:---:|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y SoD | Acceso restringido exclusivamente a personal interno de Redes TDP con Permiso DB ID 103 (`fija:po_rechazadas:read`). Prohibición estricta a perfiles de contratas EECC (`TERRITORIO_INGENIERIA_CONTRATAS` [ID 127]) bajo el principio de Segregación de Funciones. | Seguridad / Bloqueante | `MSG-FIJ-731` |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | Toda consulta, filtrado o exportación de la bandeja preserva la inmutabilidad de los datos, registrando traza de auditoría con estampa de tiempo UTC y usuario gestor sin alterar estados operativos. | Auditoría | — |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | Las órdenes de trabajo listadas en la bandeja deben pertenecer obligatoriamente a Itemplans válidos registrados en el maestro general de obras de Planta Interna. | Integridad de Entidad | — |
| `RN-FIJ-015` | Segmentación PIN | La bandeja lista exclusivamente peticiones de trabajo correspondientes a Planta Interna (`idTipoPlanta = 2`). Las órdenes de Planta Externa u otros dominios quedan excluidas. | Dominio Operativo | — |
| `RN-FIJ-019` | Formulación de Totales | El importe consolidado mostrado en la columna TOTAL debe respetar estrictamente: $\text{TOTAL} = \text{VALOR MAT} + \text{VALOR MO}$. | Validación Matemática | — |

### Mensajería Oficial del Sistema
* `MSG-FIJ-731`: *"Acceso denegado: este módulo está reservado exclusivamente a personal autorizado de Redes TDP."* (Intento de acceso por perfiles de contratas o usuarios sin Permiso DB ID 103).
* `MSG-FIJ-691`: *"Su sesión ha expirado, ingrese nuevamente al sistema."* (Token JWT caducado o inválido).
* `MSG-FIJ-692`: *"Acceso denegado: No cuenta con el permiso requerido para esta acción."* (Falta de scope `fija:po_rechazadas:read`).
* `MSG-GLO-004`: *"No se encontraron PTRs rechazadas que coincidan con los criterios de búsqueda aplicados."* (Búsqueda o filtrado sin registros coincidentes).

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:** Requiere scope OAuth2 `fija:po_rechazadas:read` (Permiso DB ID 103). Perfiles autorizados: `DESPLIEGUE_REDES_GESTOR` (ID 110), `DESPLIEGUE_REDES_JEFE` (ID 119), `DESPLIEGUE_SOPORTE` (ID 106). Headers obligatorios: `Authorization: Bearer {jwt_token}`. Claims evaluados: `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`, `custom:tipo_usuario == "INTERNO_TDP"`.
* **Endpoints API (OpenAPI 3.0 Contract):**
  * `GET /api/v1/fija/planta-interna/rechazadas`: Consulta paginada y filtrada multicriterio de órdenes de trabajo rechazadas.
    * *Query Params:* `idSubproyecto` (Long), `idEmpresaColab` (Long), `idZonal` (Long), `mesPrevisto` (Integer, 1-12), `idArea` (String: `MO_PIN`/`MAT_PIN`), `idUsuario` (Long), `search` (String), `page` (Integer, default 0), `size` (Integer, default 15), `sort` (String, default `fecPrevista,desc`).
    * *Respuestas:* `200 OK` (Set de datos paginado con 12 campos normalizados), `400 Bad Request` (Parámetros inválidos), `401 Unauthorized` (`MSG-FIJ-691`), `403 Forbidden` (`MSG-FIJ-731`).
  * `GET /api/v1/fija/planta-interna/rechazadas/filtros`: Consulta de catálogos maestros para los 6 selectores de cabecera.
    * *Respuestas:* `200 OK` (Listas de subproyectos activos PIN, contratistas, zonales, meses y áreas presupuestales).
  * `GET /api/v1/fija/planta-interna/rechazadas/exportar`: Descarga estructurada de la relación filtrada de órdenes rechazadas.
    * *Query Params:* Mismos filtros de consulta más `format` (`xlsx` o `csv`).
    * *Respuestas:* `200 OK` (Stream binario de archivo con headers `Content-Disposition: attachment; filename="ptrs_rechazadas_pin_YYYYMMDD.[ext]"`).
* **Modelo Relacional (Tablas SQL PostgreSQL Aurora Serverless v2):**
  * `fija.ptr_planta_interna`: Cabecera de órdenes de trabajo (`codigo_ptr`, `itemplan`, `id_subproyecto`, `id_zonal`, `id_empresa_colab`, `id_area`, `fec_prevista`, `valor_material`, `valor_mo`, `total_ptr`, `estado_ptr`). Filtrado por `estado_ptr = '01'` y `id_tipo_planta = 2`.
  * `fija.planobra`: Maestro central de obras (valida existencia del `itemplan` y coherencia de fase).
  * `fija.subproyecto`: Catálogo de tipologías técnicas de Planta Interna.
  * `fija.empresa_colaboradora`: Maestro de empresas contratistas homologadas.
  * `fija.zonal`: Maestro de demarcaciones territoriales y nodos operativos.
  * `fija.log_planobra`: Registro inmutable de trazabilidad de consultas y exportaciones de auditoría.
* **Eventos Asíncronos (Amazon MSK / Kafka):**
  * Operación de solo lectura (Query): No emite eventos de mutación de dominio. Las métricas de consulta y latencia se publican hacia AWS CloudWatch mediante Micrometer.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-FIJ-246 @smoke @happy_path
Escenario: Filtrado de PTRs rechazadas y visualización limpia de grilla To-Be
  Dado que el Gestor de Integratel con scope "fija:po_rechazadas:read" accede a "/bandejaRechazados"
  Cuando aplica filtros por Subproyecto "VIDEO DIGITAL" y Zonal "LIMA OESTE"
  Entonces el sistema consulta las órdenes en estado rechazado que cumplen ambos criterios
  Y renderiza la tabla "tblPtrsRechazadas" estructurada en 12 columnas con paginación de 15 registros por vista
  Y la columna ACCIÓN presenta el botón de valorización "btnValorizacion" y de edición "btnEditarPtr" sin ningún campo de texto en blanco
  Y la columna ESTADO muestra la insignia "RECHAZADA" en lugar del código numérico "01"
  Y los montos de VALOR MAT, VALOR MO y TOTAL se muestran formateados con decimales y separador de miles.

@HU-FIJ-246 @functional @data_integrity
Escenario: Carga de registro de producción y verificación de totales
  Dado que la grilla carga la orden "2019-26110103" perteneciente al Itemplan "19-2611100110"
  Entonces verifica que el Subproyecto sea "VIDEO DIGITAL" y la EECC sea "COBRA"
  Y el área corresponda a "MO_PIN" con fecha prevista "2019-12-28"
  Y el VALOR MAT sea "4,168.50" y el VALOR MO sea "453.50"
  Y el TOTAL compute exactamente "4,622.00" cumpliendo la regla RN-FIJ-019.

@HU-FIJ-246 @negative @security
Escenario: Bloqueo de acceso para empresas colaboradoras (SoD)
  Dado que un usuario con perfil de contrata "TERRITORIO_INGENIERIA_CONTRATAS" intenta acceder a "/bandejaRechazados"
  Cuando el sistema evalúa sus credenciales y scopes
  Entonces deniega el acceso respondiendo HTTP 403 Forbidden bajo la regla RN-GLO-001
  Y muestra la alerta oficial de seguridad "MSG-FIJ-731".

@HU-FIJ-246 @alternative @export
Escenario: Exportación de datos de PTRs rechazadas a Excel y CSV
  Dado que el gestor tiene una lista filtrada de órdenes en la grilla
  Cuando hace clic en "btnExportarExcel"
  Entonces descarga el archivo ".xlsx" con las 12 columnas y la integridad de metadatos
  Y al hacer clic en "btnExportarCsv" descarga el archivo delimitado por comas en codificación UTF-8.
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

### 5.1 Requisitos No Funcionales (NFR)
* **Rendimiento y Latencia (SLA):** Tiempo de respuesta del endpoint de consulta paginada $< 300\text{ ms}$ en el percentil 95 ($p95$) para un volumen de hasta 50,000 registros históricos indexados en Amazon Aurora PostgreSQL.
* **Debounce en Búsqueda Reactiva:** El control de búsqueda en memoria `txtBuscadorRapido` implementa un retardo reactivo (*debounce*) de $300\text{ ms}$ para optimizar los ciclos de renderizado en Angular 18+.
* **Seguridad y Segregación de Funciones:** Protección integral en API Gateway y Resource Server Spring Security mediante interceptores OAuth2 con validación estricta de claims institucionales.
* **Cobertura de Pruebas Automatizadas:** Cobertura de código unitario e integración $\ge 85\%$ en backend (JUnit 5, Mockito) y frontend (Jasmine, Karma).

### 5.2 Checklist Definition of Ready (DoR)
* [x] Requerimiento funcional homologado con evidencias de producción (`Bandeja PTR Rechazadas.png`).
* [x] Reglas de negocio catalogadas en el SSOT oficial (`RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-015`, `RN-FIJ-019`).
* [x] Matriz de permisos RBAC y scopes OAuth2 formalizados con Permiso DB ID 103.
* [x] Contratos OpenAPI 3.0 y modelo relacional validados contra lineamientos de CoE Arquitectura.

### 5.3 Checklist Definition of Done (DoD)
* [x] Especificación funcional y técnica redactada en Docs-as-Code bajo lineamientos de `AGENTS.md`.
* [x] CERO tags HTML y CERO caracteres tabuladores en archivos Markdown.
* [x] Diagramas Mermaid nativos sintácticamente blindados.
* [x] Visores interactivos HTML funcionales y técnicos generados con plantillas oficiales y badge `Generado`.
* [x] Suite de pruebas BDD Gherkin automatizable en pipelines de CI/CD.
