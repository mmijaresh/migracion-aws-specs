---
flow_id: "FL-FIJ-RT-EXTRACTOR"
name: "Flujo Oficial de Consola General del Extractor de Reportes"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-067"
  antecessor_stories:
    - "HU-USR-001"
  successor_stories: []
legacy_trace:
  route: "/extrac"
  permission_db_id: 28
  controller: "controllers/cf_extractor/C_extractor.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Flujo Oficial de Consola General del Extractor de Reportes (`/extrac`)

> **Identificador del Flujo:** `FL-FIJ-RT-EXTRACTOR`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_extractor/C_extractor.php`  
> **Permiso ID:** `28` (`Extractor`, Padre `239` - `Reportes`, Módulo Paquetizado: `2`) | **Ruta:** `/extrac`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-067`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`  
> **Estado:** `IN_REVIEW (Flujo de Proceso Oficial Homologado y Verificado)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente proceso de negocio norma y gobierna el funcionamiento de la **Consola General del Extractor de Reportes** (`/extrac`), el hub centralizado de business intelligence, auditoría contable y extracción masiva de datos operacionales de Red Fija. Desde esta consola única, los gestores de obra, jefes de cuadrilla, validadores y analistas de control de gestión configuran filtros multidimensionales y extraen reportes transaccionales online y consolidados offline en formatos `.xlsx`, `.csv` y `.zip`. La consola centraliza más de 40 tipologías de extracción especializadas (expedientes de Crecimiento Vertical, valorizaciones de Mano de Obra, materiales estándar y PangeaCo, licencias, liquidaciones de órdenes de compra, tramas RPA y cierres contables).

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Obra / Analista [Perfil: Gestor de Obra] | Jefe de Obra EECC [Perfil: Contratista] | Validador PQT / Presupuesto [Perfil: Validador Presupuesto] | Administrador / Soporte TI [Perfil: Administrador Central] | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Acceso a Consola Extractor (`/extrac`)** | **A / R** | C | C | I | **S** (Valida Permiso DB 28, Padre 239, Módulo 2) |
| **2. Selección de Tipología de Reporte** | **A / R** | C | C | I | **S** (Renderiza catálogo de tarjetas y botones de descarga) |
| **3. Configuración de Filtros de Extracción** | **A / R** | C | C | I | **S** (Valida rangos de fecha, zonal, EECC y proyecto) |
| **4. Generación Asíncrona de Reportes Online** | **A / R** | C | C | I | **S** (Ejecuta query en Aurora y emite stream XLSX/CSV) |
| **5. Descarga de Datasets Consolidados Offline** | **A / R** | C | C | I | **S** (Recupera archivos pre-calculados de `download/`) |
| **6. Auditoría y Trazabilidad de Descargas** | I | I | I | **A** | **S** (Registra bitácora de extracción con usuario y timestamp) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones del Proceso
1. **Sesión Activa:** Usuario con sesión corporativa autenticada en plataforma (`usernameSession`, `idPersonaSession`).
2. **Autorización RBAC:** Disponer del Permiso DB `28` asignado en el árbol de permisos de reportes (`ID_PERMISO_PADRE_REPORTES: 239`).
3. **Poblado de Datasets:** Para descargas offline (PlanObra CSV, Detalleplan, MO, MAT), el pipeline de sincronización nocturna o bajo demanda (`/reloadAllReport`) debe haber finalizado satisfactoriamente.

### 2.2 Catálogo de Tipologías de Extracción y Subflujos Especializados

Los extractores individuales derivados de esta consola residen en la subcarpeta [`extractor/`](extractor/), con su ruta HTTP real asignada:

| Categoría Operativa | Tipología de Reporte | Ruta HTTP Real | Subflujo Atómico Especializado |
|---|---|---|---|
| **Consolidado General** | Maestro PlanObra General CSV | `/excelplan` | [`planobra_csv.md`](extractor/planobra_csv.md) |
| **Consolidado General** | Detalle de Planobra CSV | `/exceldetalle` | [`detalleplan_csv.md`](extractor/detalleplan_csv.md) |
| **Consolidado General** | PlanObra en Fase Diseño | `/excelplanD` | [`generar_excel_po_diseno.md`](extractor/generar_excel_po_diseno.md) |
| **Económico y Costos** | Mano de Obra (MO) PlanObra | `/cargaMo` | [`planobra_mo_csv.md`](extractor/planobra_mo_csv.md) |
| **Económico y Costos** | Materiales Ordinarios (MAT) | `/cargaMat` | [`planobra_mat_csv.md`](extractor/planobra_mat_csv.md) |
| **Económico y Costos** | Detalle PO Propuesta Material | `/csvDetPoMat` | [`crear_csv_det_po_material.md`](extractor/crear_csv_det_po_material.md) |
| **Económico y Costos** | Auditoría y Edición de Costos | `/generar_log_editCostosObra` | [`generar_log_edit_costos_obra.md`](extractor/generar_log_edit_costos_obra.md) |
| **Económico y Costos** | Pendientes de Pago OPEX | `/generarReportePdtPagoOpex` | `generar_reporte_pdt_pago_opex.md` (Pendiente de modularización) |
| **Órdenes de Compra** | Reporte Global OC | `/descargarReporteGlobalOc` | `generar_reporte_oc_global.md` (Pendiente de modularización) |
| **Órdenes de Compra** | Reporte OC Online | `/genOCOnline` | [`gen_oc_online.md`](extractor/gen_oc_online.md) |
| **Órdenes de Compra** | Reporte OC OPEX Online | `/genOcOpexOnline` | [`gen_oc_opex_online.md`](extractor/gen_oc_opex_online.md) |
| **Órdenes de Compra** | Reporte OC OPEX Robot RPA | `/genOcOpexRobotOnline` | [`gen_oc_opex_robot_online.md`](extractor/gen_oc_opex_robot_online.md) |
| **Órdenes de Compra** | Reporte OC CAPEX RPA | `/getReporteOcCapexRPA` | [`get_reporte_oc_capex_rpa.md`](extractor/get_reporte_oc_capex_rpa.md) |
| **Órdenes de Compra** | Reporte OC OPEX RPA | `/getReporteOcOpexRPA` | [`get_reporte_oc_opex_rpa.md`](extractor/get_reporte_oc_opex_rpa.md) |
| **Órdenes de Compra** | Solicitudes OC Canceladas | `/getReporteCanceladoSolicitudOC` | `generar_reporte_cancelado_solicitud_oc.md` (Pendiente de modularización) |
| **Crecimiento Vertical** | Padrón General Edificios CV | `/generarExcelCrecVertical` | [`generar_excel_crecimiento_vertical.md`](extractor/generar_excel_crecimiento_vertical.md) |
| **Crecimiento Vertical** | Kits de Materiales CV | `/generar_excelCvKit` | [`generar_excel_cv_kit.md`](extractor/generar_excel_cv_kit.md) |
| **Crecimiento Vertical** | Mano de Obra CV | `/generar_excelCvMO` | `generar_excel_cv_mo.md` (Pendiente de modularización) |
| **Crecimiento Vertical** | Integración SIOM CV | `/generar_excelCvSiom` | [`generar_excel_cv_siom.md`](extractor/generar_excel_cv_siom.md) |
| **Crecimiento Vertical** | Cotizaciones Sisego CV | `/generar_excelCvSisego` | [`generar_excel_cv_sisego.md`](extractor/generar_excel_cv_sisego.md) |
| **Crecimiento Vertical** | Avance Operativo CV | `/getExcelAvanceCV` | [`get_excel_avance_cv.md`](extractor/get_excel_avance_cv.md) |
| **Crecimiento Vertical** | Certificación de Edificios CV | `/getExcelCertiCV` | [`get_excel_certi_cv.md`](extractor/get_excel_certi_cv.md) |
| **Crecimiento Vertical** | Itemplan Madre CV | `/getExcelItemplanMadreCV` | [`get_excel_itemplan_madre_cv.md`](extractor/get_excel_itemplan_madre_cv.md) |
| **Crecimiento Vertical** | POs Validados CV | `/getExcelPOvalidadosCV` | [`get_excel_po_validados_cv.md`](extractor/get_excel_po_validados_cv.md) |
| **Crecimiento Vertical** | Validación N1 y N2 Edificios | `/descargarValidacionN1N2Edificios` | `generar_reporte_val_n1_n2_edificios.md` (Pendiente de modularización) |
| **Crecimiento Vertical** | Edición de Atributos CV | `/getCvReportEdi` | [`get_cv_report_edi.md`](extractor/get_cv_report_edi.md) |
| **Licencias y Permisos** | Reporte Maestro Licencias CSV | `/makeCSVLic` | [`reporte_lic_csv.md`](extractor/reporte_lic_csv.md) |
| **Licencias y Permisos** | Detalle de Entidades y Permisos | `/makeCSVDetalleLic` | [`generar_excel_detalle_lic.md`](extractor/generar_excel_detalle_lic.md) |
| **Licencias y Permisos** | Licencias en Finalización | `/generar_excelLicFinalizacion` | [`generar_excel_lic_finalizacion.md`](extractor/generar_excel_lic_finalizacion.md) |
| **Licencias y Permisos** | Instrumentos Ambientales (EIA) | `/generar_excel_lic_eia` | [`generar_excel_lic_eia.md`](extractor/generar_excel_lic_eia.md) |
| **Inspección y Calidad** | Detalle Plan Inspector CIO | `/excelCio` | [`crear_csv_detalle_plan_cio.md`](extractor/crear_csv_detalle_plan_cio.md) |
| **Cotización Sisego** | Sisegos Paralizados | `/downSiPar` | [`crear_csv_sisego_paralizados.md`](extractor/crear_csv_sisego_paralizados.md) |
| **Cotización Sisego** | Reporte Maestro Cotizaciones | `/makeCSVReporteCoti` | [`generar_excel_cotizacion.md`](extractor/generar_excel_cotizacion.md) |
| **Cotización Sisego** | Tiempos y Días de Cotización | `/generar_cotizacion_dias` | [`generar_cotizacion_dias.md`](extractor/generar_cotizacion_dias.md) |
| **Cotización Sisego** | Comparativa Sisego vs Nodo | `/generarExcelComparativaSisegoNodo` | [`generar_excel_comparativa_sisego_nodo.md`](extractor/generar_excel_comparativa_sisego_nodo.md) |
| **Vales de Reserva** | Reporte General VR | `/generarReporteVR` | [`vr_con_estados_csv.md`](extractor/vr_con_estados_csv.md) |
| **Vales de Reserva** | Devolución de Vales de Reserva | `/generar_vale_reserva_dev` | [`generar_vale_reserva_dev.md`](extractor/generar_vale_reserva_dev.md) |
| **Vales de Reserva** | Materiales por Vale de Reserva | `/generar_vr_mat` | [`generar_vr_mat.md`](extractor/generar_vr_mat.md) |
| **Certificación** | Reporte N° 1 Liquidación y Cert. | `/getReporte1LiquiCert` | [`get_reporte1_liqui_cert.md`](extractor/get_reporte1_liqui_cert.md) |
| **Certificación** | Reporte N° 2 Pdt Validación PQT | `/getReporte2pdtValPqtCert` | [`get_reporte2_pdt_val_pqt_cert.md`](extractor/get_reporte2_pdt_val_pqt_cert.md) |
| **Obra Pública / Madre** | Certificación Itemplan Madre | `/generar_excelItemMadreCerti` | [`generar_excel_item_madre_certi.md`](extractor/generar_excel_item_madre_certi.md) |
| **Obra Pública / Madre** | Resumen Itemplan Madre | `/generar_excelItemMadreResumen` | [`generar_excel_item_madre_resumen.md`](extractor/generar_excel_item_madre_resumen.md) |
| **Firmas y Trazabilidad** | Firmas Digitales por Usuario | `/generar_excelUsuarioFirma` | [`generar_excel_usuario_firma.md`](extractor/generar_excel_usuario_firma.md) |
| **Firmas y Trazabilidad** | Trazabilidad y Logs de Usuario | `/getReporteTrazabilidad` | [`reporte_log_users.md`](extractor/reporte_log_users.md) |
| **Dashboard Situación** | Situación Cloud Fija y Móvil | `/actualizarReporteSituacionFija` | [`dashboard_situacion_cloud.md`](extractor/dashboard_situacion_cloud.md) |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Navegación por Catálogo de Reportes y Extracción
1. **Fase 1: Acceso a Consola y Verificación de Permisos:**
   - El usuario navega a `/extrac`. El sistema valida sesión corporativa y Permiso DB `28`.
   - Se carga la vista `vf_extractor/v_extractor.php`, organizando las tarjetas de reportes por categorías de negocio (Reportes Online, Datasets Offline, Crecimiento Vertical, Vales de Reserva, etc.).
2. **Fase 2: Selección y Parametrización:**
   - Para reportes online: El usuario define filtros específicos (fechas, zonal, EECC, fase).
   - Para reportes offline: El sistema expone la fecha del último snapshot disponible y el botón directo de descarga.
3. **Fase 3: Procesamiento y Descarga:**
   - Al pulsar sobre el reporte deseado, el navegador realiza la petición GET o POST hacia la ruta específica mapeada en la Sección 2.2.
   - El backend ejecuta la query correspondiente o lee el archivo local en `download/`, retornando el stream binario para descarga directa en el navegador.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph SG_ACCESO["Fase 1: Control de Acceso RBAC"]
        Inicio(["🟢 Inicio: Usuario solicita acceso a /extrac"]) --> EvalSesion{"¿Sesión iniciada y Permiso DB 28?"}
        EvalSesion -- "No" --> DenegarAcceso["🔴 Redirigir a Login con MSG-GLO-001"]
        EvalSesion -- "Sí" --> CargarConsola["Renderizar Consola Extractor de Reportes"]
    end

    subgraph SG_SELECCION["Fase 2: Navegación de Catálogo de Reportes"]
        CargarConsola --> ElegirCategoria{"¿Qué modalidad de reporte requiere?"}
        ElegirCategoria -- "Reporte Online Dinámico" --> ConfigFiltros["Parametrizar filtros de fecha, zonal, EECC"]
        ElegirCategoria -- "Dataset Offline Pre-calculado" --> VerificarSnapshot["Verificar timestamp de último refresco"]
    end

    subgraph SG_DESPACHO["Fase 3: Ejecución de Ruta Específica"]
        ConfigFiltros --> DespacharOnline["Invocar ruta especializada del reporte (ej. /csvDetPoMat, /genOCOnline)"]
        VerificarSnapshot --> DespacharOffline["Invocar ruta de descarga directa (ej. /excelplan, /exceldetalle)"]
        DespacharOnline --> GenerarStream["Construir archivo Excel/CSV y transmitir al navegador"]
        DespacharOffline --> TransmitirCSV["Enviar stream de archivo físico desde download/"]
    end

    GenerarStream --> FinExitoso(["🟢 Fin: Archivo descargado satisfactoriamente"])
    TransmitirCSV --> FinExitoso
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Gestor de Obra / Auditor
    participant UI as Consola Extractor (/extrac)
    participant Ctrl as C_extractor.php
    participant Model as M_extractor.php
    participant BD as Base de Datos Aurora
    participant FS as Filesystem (download/)

    Usuario ->> UI: 1. Ingresa a la ruta /extrac
    UI ->> Ctrl: 2. Solicitar Carga de Consola Central de Extractores
    Ctrl ->> BD: 3. Valida sesión y Permiso DB 28 (lib_utils->getHTMLPermisos)
    BD -->> Ctrl: 4. Permiso confirmado
    Ctrl ->> Model: 5. Consulta timestamps de última carga offline
    Model -->> Ctrl: 6. Retorna fechas de actualización
    Ctrl -->> UI: 7. Renderiza catálogo interactivo de extractores

    Usuario ->> UI: 8. Selecciona reporte específico (ej. PlanObra CSV o Detalle PO Material)
    alt Reporte Offline Pre-calculado
        UI ->> Ctrl: 9a. Solicitar Descarga de Reporte Consolidado Plan Obra Excel
        Ctrl ->> FS: 10a. Lee archivo físico download/planobra/planobraCSV.csv
        FS -->> Ctrl: 11a. Stream binario del archivo
        Ctrl -->> UI: 12a. Descarga directa en navegador (.csv)
    else Reporte Online con Filtros
        UI ->> Ctrl: 9b. Solicitar Generación y Descarga de CSV Detalle PO Material
        Ctrl ->> Model: 10b. Ejecuta query de consolidación
        Model ->> BD: 11b. SELECT masivo con filtros
        BD -->> Model: 12b. Dataset resultante
        Ctrl ->> Ctrl: 13b. Genera archivo vía PHPExcel / CSV stream
        Ctrl -->> UI: 14b. Descarga directa en navegador (.xlsx / .csv)
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Componentes UI de la Consola
| Identificador / Selector UI | Tipo de Componente | Etiqueta / Nombre Visible | Significado y Lógica de Negocio |
|---|---|---|---|
| `.navigation` | Menú Lateral | `Opciones de Sistema` | Despliega los módulos autorizados según el árbol de permisos del usuario. |
| `#data-table` | Grilla DataTables | `Listado de Reportes Disponibles` | Tabla interactiva que organiza los extractores y enlaces de descarga. |
| `.btn-descarga` | Botón Acción | `Descargar Excel / CSV` | Disparador de la petición hacia la ruta especializada correspondiente. |
| `#fechaOffline` | Etiqueta Informativa | `Última Actualización Offline` | Informa la fecha y hora en que se ejecutó el refresco del dataset off-line. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario expirada** | `MSG-GLO-002` | `usernameSession == null` | Seguridad / Core RBAC | Bloqueo transaccional | La sesión ha expirado, recargue la página para continuar. |
| **Permiso RBAC insuficiente** | `MSG-GLO-001` | `Permiso de Acceso No Otorgado [Permiso DB: 28 - Extractor de Reportes]` | Seguridad / Autorización | Bloqueo de acceso | Acceso denegado: no cuenta con privilegios para el extractor de reportes. |
| **Dataset offline no encontrado** | `MSG-FIJ-067A` | `file_exists() == false` | Infraestructura / Batch | Notificación de error | El archivo solicitado no se encuentra generado en el servidor. |
| **Error en consulta de base de datos** | `MSG-FIJ-067B` | `DB_Exception` | Base de Datos / Aurora | Interrupción de reporte | Error interno al consultar los registros del reporte solicitado. |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Control de Acceso y Sesión de Usuario):** El acceso a la consola y a cualquiera de sus rutas derivadas exige autenticación válida.
* **`RN-GLO-002` (Autorización por Perfil y Permisos RBAC):** Requiere Permiso DB `28` (`Extractor`, Padre `239`, Módulo `2`).
* **`RN-FIJ-001` (Gobernanza de Descarga Masiva y Trazabilidad):** Las descargas de datasets masivos deben preservar la consistencia de los datos consolidados y registrar bitácora para auditoría corporativa.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consola Centralizada y Catálogo General de Extractores [HU-FIJ-067]
* **Propósito Operativo:** Proveer a los usuarios autorizados de un catálogo maestro interactivo para descubrir, filtrar y descargar reportes operativos, financieros y de avance de obras, tanto en modalidad online como offline.
* **Criterios de Entrada:** Usuario autenticado con Permiso DB `28` que navega a `/extrac`.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar credenciales de sesión activa y privilegios de acceso.
  - Cargar el panel de extractores agrupado por dominios funcionales.
  - Redireccionar cada requerimiento de descarga a su ruta especializada correspondiente.
* **Resultado y Efecto de Negocio:** Generación y descarga transparente de los expedientes de datos requeridos para la toma de decisiones gerenciales y auditoría operativa.
* 📌 *Traza Legacy de Verificación:* Método `index()` en `controllers/cf_extractor/C_extractor.php` y rutas hermanas en `application/config/routes.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Auditoría Financiera y Contable:** Suministra los cortes de información para conciliación de cuentas y facturación de contratistas.
2. **Control de Gestión y Comités de Operaciones:** Alimenta los dashboards ejecutivos y reportes gerenciales periódicos.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Carga Exitosa de la Consola Extractor (Happy Path)
* **Dado que** un Gestor de Obra con Permiso DB `28` accede a la ruta `/extrac`,
* **Cuando** el controlador procesa la solicitud,
* **Entonces** el sistema valida satisfactoriamente sus privilegios, presenta el catálogo completo de categorías de reportes y muestra las opciones de descarga directa.

#### Escenario 2: Restricción por Ausencia de Permiso RBAC
* **Dado que** un usuario sin Permiso DB `28` intenta ingresar a `/extrac`,
* **Cuando** el backend ejecuta la verificación de permisos,
* **Entonces** el sistema bloquea el acceso y redirige al usuario con el mensaje formal `MSG-GLO-001`.

### 8.4 Bitácora de Control de Versiones

| Versión | Fecha | Autor / Rol | Descripción del Cambio |
|:---:|:---:|:---|:---|
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Documento borrador inicial del flujo extractor. |
| `2.0.0` | 2026-10-14 | Antigravity AI / Validador CoE | Reestructuración canónica completa a 8 secciones según SKILL.md: eliminación de secciones dummy/falsas, mapeo exhaustivo del catálogo de subflujos en `extractor/` con sus rutas HTTP reales en `routes.php`, diagramas Mermaid con lenguaje 100% de negocio y alineación INVEST con `HU-FIJ-067`. |
| `2.1.0` | 2026-10-29 | Antigravity AI / Subagente Especializado | Homologación 1:1 Docs-as-Code: absorción de bitácora en Sección 8.4 (eliminación de Sección 9 externa), purificación de lenguaje gerencial en Sequence Diagram, traducción semántica de perfiles y permisos RBAC, y depuración de enlaces a subflujos en disco. |
