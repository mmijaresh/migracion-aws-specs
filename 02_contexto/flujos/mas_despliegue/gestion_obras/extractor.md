---
flow_id: "FLUJO-MAS-GES-EXTRACTOR-HUB"
name: "Flujo de Gestión de Obras: Consola Hub del Extractor Analítico Masivo"
domain: "mas_despliegue"
subdomain: "gestion_obras"
application: "Plan Obra 2.1 / HubLean"
version: "2.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-GES-013"
  subflows:
    - "extractor_reporte_planobra.md"
    - "extractor_reporte_orden_compra.md"
    - "extractor_reporte_partidas.md"
    - "extractor_licencia_eia.md"
    - "extractor_impacto_ambiental.md"
    - "extractor_oc_firma_digital_capex.md"
    - "extractor_partidas_sbe.md"
    - "extractor_reporte_bandeja_cert.md"
    - "extractor_oc_firma_digital_opex.md"
    - "extractor_reporte_po_suministro.md"
    - "extractor_movimientos_itemplan.md"
    - "extractor_oc_huawei.md"
    - "extractor_oc_grupal.md"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "extrac"
  permission_db_id: 28
  module_parent_id: 54
  controller: "controllers/cf_extractor/C_extractor.php"
  view: "views/vf_extractor/v_extractor.php"
  module_js:
    - "cdn.jsdelivr.net/npm/alertifyjs@1.11.0/build/alertify.min.js"
target_architecture:
  frontend: "Angular 18+ (LTS / Standalone Hub Dashboard / SheetJS)"
  backend: "Genesis / Spring Boot 3 (Java 21+ / Apache POI Streaming)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-MAS-010"
  - "RN-MAS-011"
  - "RN-MAS-013"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo de Gestión de Obras: Consola Hub del Extractor Analítico Masivo

> **Identificador:** `FLUJO-MAS-GES-EXTRACTOR-HUB`  
> **Propósito Operativo:** Administrar la consola centralizadora y hub de reportería analítica, extracción transaccional y generación masiva de datos operacionales y financieros para obras de Planta Interna y Despliegue Móvil en Más Despliegue. Este hub organiza y canaliza el acceso hacia los 13 extractores especializados en línea, permitiendo a analistas de control de gestión, auditores y gestores técnicos descargar dataframes completos en formatos XLSX y CSV delimitados, optimizados para grandes volúmenes de datos.  
> **Ruta Legacy de Acceso:** Menú Principal -> Proceso + Despliegues -> *Extractor* (`/extrac`) | Permiso DB: `28` (Padre `54`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Gestión de Obras (`gestion_obras`)  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo y Arquitectura del Módulo
Gobernar la consola integral de reportería analítica (`/extrac`), articulando el catálogo de 13 extractores operacionales activos validados en el código legacy del sistema (`C_extractor.php` / `v_extractor.php`):

1. **`ITEMPLAN` -> PLANOBRA (`/reportePlanobra1`, `/reportePlanobra`):** Padrón consolidado maestro de obras (individuales y bolsas) con fechas, estados, costos MO/SAP, PEP2, CECO, AF, Línea OPEX y detalle geográfico.  
   👉 **Flujo Específico:** [`extractor_reporte_planobra.md`](extractor_reporte_planobra.md).
2. **`OC CAPEX/OPEX` -> ORDEN DE COMPRA (`/reporteOC1`, `/reporteOC`):** Consolidado de solicitudes de órdenes de compra (Creación, Edición, Certificación, Anulación), PEP1, PEP2, Cestas, OC y contratos marco.  
   👉 **Flujo Específico:** [`extractor_reporte_orden_compra.md`](extractor_reporte_orden_compra.md).
3. **`PARTIDAS` -> PARTIDAS (`/reportePartidas`):** Desglose de partidas de mano de obra (PTR), actividades, baremos, precios unitarios, metrados y costos contractuales.  
   👉 **Flujo Específico:** [`extractor_reporte_partidas.md`](extractor_reporte_partidas.md).
4. **`LICENCIA EIA.` -> LICENCIA EIA (`/generarLicenciaEIA`):** Seguimiento a expedientes de licencias de Estudio de Impacto Ambiental, entidades reguladoras, comprobantes y vigencias.  
   👉 **Flujo Específico:** [`extractor_licencia_eia.md`](extractor_licencia_eia.md).
5. **`IMPACTO AMBIENTAL` -> IMPACTO AMBIENTAL (`/generarImpactoAmbiental`):** Reporte ambiental multicapa con hojas de Entidad Ambiental, Compromisos y Evidencias fotográficas/documentales.  
   👉 **Flujo Específico:** [`extractor_impacto_ambiental.md`](extractor_impacto_ambiental.md).
6. **`OC FIRMA DIGITAL CAPEX` -> Oc Firma (`/generarFirmaDigital`):** Auditoría y estado del circuito de firmas digitales para órdenes de compra bajo modalidad de inversión (CAPEX).  
   👉 **Flujo Específico:** [`extractor_oc_firma_digital_capex.md`](extractor_oc_firma_digital_capex.md).
7. **`PARTIDAS SBE` -> Partidas SBE (`/generarPartidaSBE`):** Catálogo tarifario de partidas bajo modalidad de Subproyecto Básico Estandarizado (SBE) por zona y contrata.  
   👉 **Flujo Específico:** [`extractor_partidas_sbe.md`](extractor_partidas_sbe.md).
8. **`REPORTE BANDEJA CERT.` -> Sol. OC Fija / Mas desp. (`/generarExcelCertiPresupuestal`, `/generarExcelSolOcFijaMasDep`):** Conciliación cruzada de solicitudes de certificación presupuestal y análisis de quiebres entre Fija y Más Despliegue.  
   👉 **Flujo Específico:** [`extractor_reporte_bandeja_cert.md`](extractor_reporte_bandeja_cert.md).
9. **`OC FIRMA DIGITAL OPEX` -> Oc Firma. Opex (`/generarFirmaDigitalOpex`):** Auditoría y estado del circuito de firmas digitales para órdenes de compra de gasto operativo (OPEX).  
   👉 **Flujo Específico:** [`extractor_oc_firma_digital_opex.md`](extractor_oc_firma_digital_opex.md).
10. **`REPORTE PO SUMINISTRO` -> Po Suministro (`/generarReporteEquipo`):** Detalle de Órdenes de Pedido de suministro de equipos y materiales asociados a subproyectos móviles.  
    👉 **Flujo Específico:** [`extractor_reporte_po_suministro.md`](extractor_reporte_po_suministro.md).
11. **`MOVIMIENTOS ITEMPLAN` -> MOVIMIENTOS ITEMPLAN (`/get-data-movimientos-itemplan`):** Trazabilidad histórica cronológica de transiciones de estado, fechas y usuarios auditores por obra.  
    👉 **Flujo Específico:** [`extractor_movimientos_itemplan.md`](extractor_movimientos_itemplan.md).
12. **`OC HUAWEI` -> CERTIFICACION HUAWEI (`/reporteOCHuawei`):** Reporte financiero y operativo focalizado para la Empresa Colaboradora Huawei (`idEmpresaColab = 9`).  
    👉 **Flujo Específico:** [`extractor_oc_huawei.md`](extractor_oc_huawei.md).
13. **`OC GRUPAL` -> OC GRUPAL (`/reporteOCBolsa`):** Padrón de solicitudes de OC en modalidad Grupal / Bolsa de Compras con vinculación de obras hijas y quiebres.  
    👉 **Flujo Específico:** [`extractor_oc_grupal.md`](extractor_oc_grupal.md).

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Analista de Gestión (TDP) | Gestor de Despliegue / EECC | Auditor Financiero / GETEC | HubLean Backend (Core) |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso a Consola Extractor (DB 28)** | **A / R** | C | C | **S** (Valida Permiso RBAC) |
| **2. Selección de Tarjeta de Reporte** | **A / R** | R | R | **S** (Renderiza Opciones) |
| **3. Procesamiento Asíncrono / Streaming** | I | I | I | **R** (Ejecuta Query Optimizado) |
| **4. Descarga de Archivo (XLSX / CSV)** | **A / R** | **A / R** | **A / R** | **S** (Genera Archivo en Cliente) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa Macro (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Control de Acceso y Renderizado de Consola"]
        start_node(["🟢 Inicio: Acceso a /extrac"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> check_perm{"❓ ¿Cuenta con Permiso DB ID 28?"}
        check_perm -- "No" --> redirect_login
        check_perm -- "Sí" --> render_hub["📋 Renderizar Consola Extractor: Pestaña Online"]
    end

    subgraph S2 ["2. Catálogo de Extractores Operacionales"]
        render_hub --> select_report{"🧭 Selección de Tarjeta de Extractor"}
        select_report -- "1. ITEMPLAN" --> rep_plan["📥 PLANOBRA (/reportePlanobra1)"]
        select_report -- "2. OC CAPEX/OPEX" --> rep_oc["📥 ORDEN DE COMPRA (/reporteOC1)"]
        select_report -- "3. PARTIDAS" --> rep_part["📥 PARTIDAS (/reportePartidas)"]
        select_report -- "4. LICENCIA EIA" --> rep_eia["📥 LICENCIA EIA (/generarLicenciaEIA)"]
        select_report -- "5. IMPACTO AMBIENTAL" --> rep_amb["📥 IMPACTO AMBIENTAL (/generarImpactoAmbiental)"]
        select_report -- "6. OC FIRMA CAPEX" --> rep_f_capex["📥 Oc Firma CAPEX (/generarFirmaDigital)"]
        select_report -- "7. PARTIDAS SBE" --> rep_sbe["📥 Partidas SBE (/generarPartidaSBE)"]
        select_report -- "8. BANDEJA CERT" --> rep_cert["📥 Sol. OC Fija/Mas Desp (/generarExcelCertiPresupuestal)"]
        select_report -- "9. OC FIRMA OPEX" --> rep_f_opex["📥 Oc Firma OPEX (/generarFirmaDigitalOpex)"]
        select_report -- "10. PO SUMINISTRO" --> rep_po_sum["📥 Po Suministro (/generarReporteEquipo)"]
        select_report -- "11. MOVIMIENTOS IP" --> rep_mov["📥 MOVIMIENTOS ITEMPLAN (/get-data-movimientos-itemplan)"]
        select_report -- "12. OC HUAWEI" --> rep_huawei["📥 CERTIFICACION HUAWEI (/reporteOCHuawei)"]
        select_report -- "13. OC GRUPAL" --> rep_grupal["📥 OC GRUPAL (/reporteOCBolsa)"]
    end

    subgraph S3 ["3. Mecanismo de Generación y Descarga"]
        rep_plan --> stream_json["⚙️ Petición Asíncrona POST -> Retorna JSON {data, columns}"]
        rep_oc --> stream_json
        rep_grupal --> stream_json
        stream_json --> xlsx_front["📊 Ensamblado en Navegador con SheetJS (.xlsx)"]

        rep_part --> file_base64["⚙️ Petición Asíncrona POST -> Retorna Archivo Base64"]
        rep_amb --> file_base64
        rep_f_capex --> file_base64
        rep_sbe --> file_base64
        rep_cert --> file_base64
        rep_f_opex --> file_base64
        rep_po_sum --> file_base64
        rep_huawei --> file_base64
        file_base64 --> blob_dl["💾 Descarga de Archivo Excel (.xls/.xlsx)"]

        rep_eia --> direct_get["⚙️ Descarga Directa GET (Stream de Salida)"]
        rep_mov --> direct_get
        direct_get --> blob_dl

        xlsx_front --> end_node(["🔴 Fin: Extracción Descargada"])
        blob_dl --> end_node
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Analista / Auditor
    participant UI as Consola Web (/extrac)
    participant Core as Backend HubLean (C_extractor)
    participant Model as m_extractor / SolicitudBolsa_model
    participant DB as Aurora PostgreSQL (DB)

    Usuario->>UI: 1. Ingresa a /extrac
    UI->>Core: 2. GET /extrac
    Core->>Core: 3. Validar sesión activa y permiso DB 28
    Core->>Model: 4. getFechaCargaMoMat()
    Model->>DB: 5. SELECT MAX(fecha) FROM log_carga_offline
    DB-->>Model: 6. Fecha última carga
    Core-->>UI: 7. Renderiza vista v_extractor con las 13 tarjetas de reporte

    alt Generación Frontend (SheetJS)
        Usuario->>UI: 8a. Clic en tarjeta (ej. PLANOBRA u ORDEN DE COMPRA)
        UI->>Core: 9a. POST /reportePlanobra1 o /reporteOC1
        Core->>Model: 10a. getReportePlanobra(idEECC)
        Model->>DB: 11a. SELECT consolidado de obras / solicitudes OC
        DB-->>Model: 12a. Cursor de datos
        Core-->>UI: 13a. Retorna JSON { error: 0, data: [...], columns: {...} }
        UI->>UI: 14a. XLSX.utils.aoa_to_sheet() y descarga en navegador
    else Generación Backend (PHP / Base64)
        Usuario->>UI: 8b. Clic en tarjeta (ej. PARTIDAS o IMPACTO AMBIENTAL)
        UI->>Core: 9b. POST /reportePartidas o /generarImpactoAmbiental
        Core->>Model: 10b. Consultar datos de partidas / entidades
        Model->>DB: 11b. Ejecutar consulta SQL
        DB-->>Model: 12b. Resultados de consulta
        Core->>Core: 13b. Ensamblar libro Excel con PhpSpreadsheet / PHPExcel
        Core-->>UI: 14b. Retorna JSON { error: 0, archivo: "data:application/vnd.ms-excel;base64,..." }
        UI->>UI: 15b. Dispara descarga automática del archivo binario
    end
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de Navegación de la Consola Principal
| Control UI | Selector DOM / ID | Tipo Funcional | Acción / Disparador | Comportamiento y Efecto |
|---|---|---|---|---|
| **Pestaña Online** | `a[href="#extract1"]` | Tab de Navegación | `(click)` | Despliega la grilla de los 13 extractores en línea. Pestaña activa por defecto. |
| **Pestaña Offline** | `a[href="#extract2"]` | Tab de Navegación | `(click)` | Contenedor histórico para descargas programadas en segundo plano. |
| **Tarjeta PLANOBRA** | `.col-reporte:nth(1)` | Botón Acción | `onclick="descargarPlanobra()"` | Invoca `/reportePlanobra1` y exporta padrón maestro de obras. |
| **Tarjeta ORDEN DE COMPRA** | `.col-reporte:nth(2)` | Botón Acción | `onclick="descargarReporteOC()"` | Invoca `/reporteOC1` y exporta consolidados de órdenes de compra. |
| **Tarjeta PARTIDAS** | `.col-reporte:nth(3)` | Botón Acción | `onclick="descargarReportePartidas()"` | Invoca `/reportePartidas` y exporta partidas y metrados de obra. |
| **Tarjeta LICENCIA EIA** | `.col-reporte:nth(4)` | Enlace Descarga | `href="generarLicenciaEIA"` | Invoca `/generarLicenciaEIA` y genera stream de licencias ambientales. |
| **Tarjeta IMPACTO AMBIENTAL**| `.col-reporte:nth(5)` | Botón Acción | `onclick="descargarImpactoAmbiental()"` | Invoca `/generarImpactoAmbiental` y descarga libro multi-hoja. |
| **Tarjeta Oc Firma CAPEX** | `.col-reporte:nth(6)` | Botón Acción | `onclick="generarFirmaDigital()"` | Invoca `/generarFirmaDigital` y exporta trazabilidad de firmas CAPEX. |
| **Tarjeta Partidas SBE** | `.col-reporte:nth(7)` | Botón Acción | `onclick="generarPartidaSBE()"` | Invoca `/generarPartidaSBE` y descarga tarifario de partidas SBE. |
| **Tarjeta Sol. OC Fija / Mas Desp**| `.col-reporte:nth(8)` | Botón Acción | `onclick="generarExcelCertiPresupuestal()"` | Invoca `/generarExcelCertiPresupuestal` y concilia certificaciones. |
| **Tarjeta Oc Firma OPEX** | `.col-reporte:nth(9)` | Botón Acción | `onclick="generarFirmaDigitalOpex()"` | Invoca `/generarFirmaDigitalOpex` y exporta trazabilidad de firmas OPEX. |
| **Tarjeta Po Suministro** | `.col-reporte:nth(10)` | Botón Acción | `onclick="generarReporteEquipo()"` | Invoca `/generarReporteEquipo` y exporta órdenes de suministro. |
| **Tarjeta MOVIMIENTOS ITEMPLAN**| `.col-reporte:nth(11)` | Enlace Ventana | `onclick="descargarReporteMovimientosIp()"` | Abre `/get-data-movimientos-itemplan?tipo=excel` en nueva pestaña. |
| **Tarjeta CERTIFICACION HUAWEI**| `.col-reporte:nth(12)` | Botón Acción | `onclick="descargarReporteOCHuawei(9)"` | Invoca `/reporteOCHuawei` filtrado para Huawei (`idEmpresaColab = 9`). |
| **Tarjeta OC GRUPAL** | `.col-reporte:nth(13)` | Botón Acción | `onclick="descargarReporteOcBolsa()"` | Invoca `/reporteOCBolsa` y exporta solicitudes en modalidad de bolsa. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico Legacy | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión expirada al solicitar reporte | `MSG-MAS-EXT-001` | `$idUsuario == null` | SEGURIDAD / RBAC | Redirección a login | "Su sesión ha expirado, ingrese nuevamente." |
| Usuario sin permiso DB 28 | `MSG-MAS-EXT-002` | `!$result['hasPermiso']` | SEGURIDAD / RBAC | Bloqueo y redirección a login | "Acceso denegado: no cuenta con privilegios para el Extractor." |
| Sin registros para la contrata en sesión | `MSG-MAS-EXT-003` | `empty($listaReporte)` | GESTIÓN DE OBRAS | Notificación en pantalla | "No se encontraron registros para los criterios del reporte." |
| Error al generar archivo Excel en servidor | `MSG-MAS-EXT-004` | `Exception en catch` | ARQUITECTURA / SERVICIOS | Alerta visual en cliente | "Ocurrió un error al generar el archivo, inténtelo nuevamente." |
| Perfil no autorizado para Movimientos IP | `MSG-MAS-EXT-005` | `!$this->isTdp` | SEGURIDAD / RBAC | Bloqueo de descarga | "No tiene accesos a esta sección." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-001` (Integridad de Datos de Obra y Consistencia Maestra):** Todos los extractores reflejan con fidelidad matemática el estado de la base de datos operativa sin filtrados destructivos.
* **`RN-MAS-010` (Tratamiento Presupuestal OPEX vs CAPEX):** Los reportes de Órdenes de Compra y Firmas Digitales discriminan estrictamente entre fondos de capital (PEP1, PEP2) y gasto operativo (CECO, Cuenta, Área Funcional, Línea OPEX).
* **`RN-MAS-011` (Asociación Jerárquica a Itemplan Grupal):** Los extractores maestros integran y distinguen obras individuales de contenedores de bolsa (`itemplan_bolsa`).
* **`RN-MAS-013` (Consolidación de Órdenes de Compra Bolsa):** El extractor de OC Grupal refleja los consumos y techos aprobados ante SAP ERP.
* **`RN-GLO-001` (Auditoría Inmutable):** Las descargas masivas conservan trazabilidad del usuario solicitante y timestamp de generación.
* **`RN-GLO-002` (Autenticación y Perfilamiento RBAC):** Si el usuario pertenece a una Empresa Colaboradora (`isEECC = true`), la consulta acota estrictamente los datos al identificador de su empresa (`idEmpresaColab = idEECC`).

---

## 6. Desglose Operacional y Matriz de Flujos Dedicados

| Submódulo / Extractor | Ruta HTTP Legacy | Método Controlador | Tipo Salida | Archivo de Flujo Específico Dedicado |
|---|---|---|:---:|---|
| **1. Reporte PlanObra Maestro** | `/reportePlanobra1` | `reportePlanObra()` | XLSX (SheetJS) | [`extractor_reporte_planobra.md`](extractor_reporte_planobra.md) |
| **2. Reporte Órdenes de Compra** | `/reporteOC1` | `nuevoReporteOrdenCompra()` | XLSX (SheetJS) | [`extractor_reporte_orden_compra.md`](extractor_reporte_orden_compra.md) |
| **3. Reporte de Partidas MO** | `/reportePartidas` | `generalExcelPartidas()` | XLS (Base64) | [`extractor_reporte_partidas.md`](extractor_reporte_partidas.md) |
| **4. Licencia EIA** | `/generarLicenciaEIA` | `generarLicenciaEIA()` | XLS (Stream) | [`extractor_licencia_eia.md`](extractor_licencia_eia.md) |
| **5. Impacto Ambiental Multicapa** | `/generarImpactoAmbiental` | `generarImpactoAmbiental()` | XLS (Multi-Hoja) | [`extractor_impacto_ambiental.md`](extractor_impacto_ambiental.md) |
| **6. OC Firma Digital CAPEX** | `/generarFirmaDigital` | `generarFirmaDigital()` | XLS (Base64) | [`extractor_oc_firma_digital_capex.md`](extractor_oc_firma_digital_capex.md) |
| **7. Partidas SBE** | `/generarPartidaSBE` | `generarPartidaSBE()` | XLS (Base64) | [`extractor_partidas_sbe.md`](extractor_partidas_sbe.md) |
| **8. Bandeja Certificación Presup.** | `/generarExcelCertiPresupuestal` | `generarExcelCertiPresupuestal()` | XLS (Base64) | [`extractor_reporte_bandeja_cert.md`](extractor_reporte_bandeja_cert.md) |
| **9. OC Firma Digital OPEX** | `/generarFirmaDigitalOpex` | `generarFirmaDigitalOpex()` | XLS (Base64) | [`extractor_oc_firma_digital_opex.md`](extractor_oc_firma_digital_opex.md) |
| **10. PO de Suministro / Equipos** | `/generarReporteEquipo` | `getReporteEquipos()` | XLS (Base64) | [`extractor_reporte_po_suministro.md`](extractor_reporte_po_suministro.md) |
| **11. Movimientos Itemplan (Log)** | `/get-data-movimientos-itemplan`| `getDataMovimientosIp()` | XLSX (Stream) | [`extractor_movimientos_itemplan.md`](extractor_movimientos_itemplan.md) |
| **12. Certificación OC Huawei** | `/reporteOCHuawei` | `generarExcelOcHuawei()` | XLSX (Base64) | [`extractor_oc_huawei.md`](extractor_oc_huawei.md) |
| **13. Solicitud OC Grupal Bolsa** | `/reporteOCBolsa` | `generarExcelSolicitudOCbolsa()`| XLSX (SheetJS) | [`extractor_oc_grupal.md`](extractor_oc_grupal.md) |

### 6.1 Criterios de Aceptación (BDD Gherkin)

```gherkin
@FLUJO-MAS-GES-EXTRACTOR-HUB @smoke @happy_path
Escenario: Acceso a la Consola Hub del Extractor y renderizado de los 13 extractores en línea
  Dado que un usuario con rol "ROLE_ANALISTA_GESTION" y permiso DB 28 tiene sesión activa
  Cuando navega a "/mas-despliegue/gestion-obras/extractor"
  Entonces el sistema renderiza la vista principal del Hub de Extractores en la pestaña "Online"
  Y despliega las 13 tarjetas interactivas de extracción: "PLANOBRA.", "ORDEN DE COMPRA.", "PARTIDAS.", "LICENCIA EIA.", "IMPACTO AMBIENTAL", "Oc Firma.", "Partidas SBE", "Sol. OC Fija / Mas desp.", "Oc Firma. Opex", "Po Suministro", "MOVIMIENTOS ITEMPLAN", "CERTIFICACION HUAWEI." y "OC GRUPAL"
  Y habilita la ejecución y descarga asíncrona para cada una de ellas según los privilegios del usuario

@FLUJO-MAS-GES-EXTRACTOR-HUB @negative @security
Escenario: Bloqueo de acceso por ausencia de permiso DB 28
  Dado que un usuario autenticado carece del permiso DB 28 para el Extractor
  Cuando intenta acceder a "/extrac"
  Entonces el sistema bloquea el acceso mostrando "MSG-MAS-EXT-002"
  Y redirige al usuario a la pantalla de login
```
