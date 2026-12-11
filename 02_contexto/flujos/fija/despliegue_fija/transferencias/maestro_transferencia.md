---
flow_id: "FL-FIJ-PADRE-231"
name: "Flujo Maestro Orquestador - Módulo de Transferencias e Ingestas Masivas"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
route: "/reloadAllReport"
legacy_trace:
  route: "/reloadAllReport"
  controller: "C_transferencias"
  method: "reloadAllReport"
  permission_db_id: 280
  tables_read: ["planobra", "siom_nodo"]
  views: ["v_transferencia"]

parent_flow: "NONE"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-254"
    - "HU-FIJ-255"
    - "HU-FIJ-256"
child_flows:
  - "transferencias-transferencias_sap_v2.md"
  - "transferencias-ingesta_txt_sj1.md"
  - "transferencias-carga_masiva_sj2.md"
  - "transferencias-motor_presupuesto_uppfv2.md"
  - "transferencias-reparalizacion_presupuesto.md"
  - "transferencia-actualizar_reportes_offline.md"
  - "transferencia-carga_archivo_sap_oc.md"
  - "transferencia-carga_trazabilidad_rpa_oc.md"
  - "transferencia-cargar_archivo_cms.md"
  - "transferencias-cargar_archivo_sap_materiales_po.md"
  - "transferencias-transferencia_siom.md"
  - "flujo_integracion_sirope_ws.md"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Flujo Maestro Orquestador: Módulo de Transferencias e Ingestas Masivas (`FL-FIJ-PADRE-231`)

> **Identificador del Flujo:** `FL-FIJ-PADRE-231`  
> **Tipo de Documento:** Flujo Maestro Orquestador / Índice Técnico SSOT  
> **Dominio de Negocio:** `fija` (Red Fija - Planta Externa, Interna y Despliegue)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Módulo:** `2` (Módulo Paquetizado) | **Permiso Padre:** `231` (`Transferencias`) / `227` (`Nuevo Modelo Transferencias`)  
> **Alcance de la Carpeta:** 12 Especificaciones Raíz + 21 Subflujos de Reportería Off-Line (33 Documentos Oficiales)  
> **Estado:** `VALIDATED (Índice Maestro Oficial Canónico)`  

---

## 1. Propósito, Arquitectura y Mapa Mental del Dominio

El presente documento actúa como el **Índice Maestro, Guía Operacional y Fuente Única de Verdad (SSOT)** para todos los procesos de transferencia, ingesta masiva, interfaces externas, recálculo presupuestal y sincronización de datos de la carpeta `02_contexto/flujos/fija/despliegue_fija/transferencias/`.

### 1.1 Mapa de Capacidades por Familias Operativas
El subsistema de transferencias se agrupa en **4 Familias Funcionales**:

1. **Familia 1: Presupuesto y Grafos SAP V2 (`/sapfiv2`):**
   Orquesta la conciliación económica de 17 columnas desde SAP ERP, estructuración jerárquica (Padre/Hijo/PEP), carga masiva a base de datos, ejecución de 7 procedimientos almacenados de grafos/materiales/SISEGO y renotificación de obras paralizadas por presupuesto a campo.
2. **Familia 2: Reportería y Consolidación Batch Off-Line (`/reloadAllReport`):**
   Pipeline secuencial de 21 lotes asíncronos que sincroniza archivos SFTP de postes, acometidas, ductos, cámaras, cableados PKP, terminales CTO, órdenes de trabajo, UIPs, edificios, consolidación PlanObra, mano de obra, materiales convencionales y PangeaCo, diagnósticos PEP Sisego y reservas SAP.
3. **Familia 3: Interfaces Externas y Cuadrillas de Campo (SIOM, CMS, SIROPE):**
   Sincronización de avance técnico de órdenes de servicio desde SIOM (`/cargarOSSIOM`), regularización de edificios y CTOs de crecimiento vertical desde CMS (`/cargarCMS`) y el bus SOAP/WSDL de integración con SIROPE (`flujo_integracion_sirope_ws.md`).
4. **Familia 4: Automatización RPA y Precios SAP (RPA OC, Precios PO MAT):**
   Ingesta de números de OC y estados SAP procesados por robots RPA (`/cargaArchivoSapOC`), trazabilidad de logs RPA (`/getMasiveTrazabilidadRPA`) y actualización masiva de precios unitarios de materiales (`/cargarSapMatPO`).

---

## 2. Matriz Maestra de Permisos DB, Roles RBAC y Rutas

La siguiente tabla unifica la gobernanza de accesos, vinculando el ID de permiso de base de datos con los perfiles autorizados en el catálogo maestro (`catalogo_maestro_fija.json`):

| Permiso DB | Nombre del Permiso en BD | Ruta Endpoint AJAX | Controlador Backend Resuelto | Perfiles Autorizados (SSOT) |
|:---:|---|---|---|---|
| **279** | Transferencias SAP V2 | `/sapfiv2`<br>`/upsf1v2`<br>`/upsf2v2`<br>`/upPFV2`<br>`/reParalizacionPpto` | `cf_tranferencias/C_tranferencia_sap_fija_v2.php` | `4` (ADMINISTRADOR)<br>`45` (CAP)<br>`101` (SOPORTE)<br>`106` (DESPLIEGUE_SOPORTE)<br>`149` (TI_SOPORTE) |
| **280** | Actualizar Reportes OFF LINE | `/reloadAllReport` (y 21 submétodos) | `cf_tranferencias/C_tranferencia_wu_reload_reports.php` | `4` (ADMINISTRADOR)<br>`45` (CAP)<br>`101` (SOPORTE)<br>`149` (TI_SOPORTE) |
| **338** | Cargar SAP Mat PO | `/cargarSapMatPO` | `cf_tranferencias/C_carga_archivo_precio_unitario_sap.php` | `4` (ADMINISTRADOR)<br>`45` (CAP)<br>`101` (SOPORTE)<br>`149` (TI_SOPORTE) |
| **345** | Cargar Archivo OS SIOM | `/cargarOSSIOM`<br>`/procesarArchivoOSSIOM`<br>`/actualizarSIOMOBRA` | `cf_tranferencias/C_cargar_archivo_os_siom.php` | `4` (ADMINISTRADOR)<br>`45` (CAP) |
| **350** | Cargar Archivo CMS | `/cargarCMS`<br>`/procesarCMS` | `cf_tranferencias/C_cargar_archivo_cms.php` | `4` (ADMINISTRADOR) |
| **407** | Carga Archivo SAP OC | `/cargaArchivoSapOC`<br>`/cargarArchivoSapOC` | `cf_tranferencias/C_carga_archivo_sap_oc.php` | `4` (ADMINISTRADOR)<br>`45` (CAP) |
| **417** | Carga Trazabilidad RPA OC | `/getMasiveTrazabilidadRPA`<br>`/procesarArchivoTrazabilidadRPAOC` | `cf_tranferencias/C_carga_archivo_trazabilidad_rpa_oc.php` | `4` (ADMINISTRADOR)<br>`101` (SOPORTE)<br>`149` (TI_SOPORTE) |
| **N/A** | Servicio Integración SIROPE | `POST /sendlmcm`<br>`GET /upsirope` | `cf_servicios/c_integracion_sirope_envio_materiales.php`<br>`cf_sirope/c_carga_sirope.php` | Conexión SOAP WSDL / Sistema Desatendido |

---

## 3. Índice Maestro de Especificaciones Técnicas (Catálogo 1:1)

### 3.1 Especificaciones Raíz de la Carpeta `transferencias/`

| Archivo de Especificación | Flow ID | Ruta Endpoint | Alcance y Función Operacional Principal | Estado |
|---|---|---|---|:---:|
| [transferencias-transferencias_sap_v2.md](transferencias-transferencias_sap_v2.md) | `FL-FIJ-RT-SAPFIV2` | `/sapfiv2` | **Consola Maestra SAP V2:** Monitor PEP (`tablaEvaluaPep`), coordinación de SJ1/SJ2, recálculo presupuestal y paralizaciones. | `VALIDATED` |
| [transferencias-ingesta_txt_sj1.md](transferencias-ingesta_txt_sj1.md) | `FL-FIJ-RT-UPSF1V2` | `/upsf1v2` | **Fase SJ1:** Ingesta multipart de archivo `.txt`, validación de 17 columnas y normalización jerárquica Padre/Hijo/PEP. | `VALIDATED` |
| [transferencias-carga_masiva_sj2.md](transferencias-carga_masiva_sj2.md) | `FL-FIJ-RT-UPSF2V2` | `/upsf2v2` | **Fase SJ2:** Carga masiva atómica con `LOAD DATA LOCAL INFILE` en `sap_fija`, depuración en `sap_detalle` y análisis SIROPE. | `VALIDATED` |
| [transferencias-motor_presupuesto_uppfv2.md](transferencias-motor_presupuesto_uppfv2.md) | `FL-FIJ-RT-UPPFV2` | `/upPFV2` | **Motor Presupuestal:** Transacción ACID de 7 procedimientos almacenados de grafos, saldos de materiales y solicitudes SISEGO. | `VALIDATED` |
| [transferencias-reparalizacion_presupuesto.md](transferencias-reparalizacion_presupuesto.md) | `FL-FIJ-RT-REPARALIZACIONPPTO` | `/reParalizacionPpto` | **Renotificación de Paralizaciones:** Detección de Itemplans detenidos por fondos (Motivos 11, 75) y despacho HTTPS a SIGOPLUS/SMART. | `VALIDATED` |
| [transferencia-actualizar_reportes_offline.md](transferencia-actualizar_reportes_offline.md) | `FL-FIJ-RT-RELOADALLREPORT` | `/reloadAllReport` | **Consola Maestra Off-Line:** Orquestador interactivo que coordina la ejecución secuencial de los 21 lotes batch. | `IN_REVIEW` |
| [transferencia-carga_archivo_sap_oc.md](transferencia-carga_archivo_sap_oc.md) | `FL-FIJ-RT-CARGAARCHIVOSAPOC` | `/cargaArchivoSapOC` | **Carga Masiva SAP OC:** Ingesta de archivos Excel con números de OC de materiales/servicios y transición masiva de solicitudes. | `VALIDATED` |
| [transferencia-carga_trazabilidad_rpa_oc.md](transferencia-carga_trazabilidad_rpa_oc.md) | `FL-FIJ-RT-GETMASIVETRAZABILIDADRPA` | `/getMasiveTrazabilidadRPA` | **Trazabilidad RPA OC:** Ingesta de bitácoras del robot RPA, actualización de estado en `solicitud_orden_compra` y auditoría en `log_trazabilidad_solicitud_oc`. | `VALIDATED` |
| [transferencia-cargar_archivo_cms.md](transferencia-cargar_archivo_cms.md) | `FL-FIJ-RT-CARGARCMS` | `/cargarCMS` | **Carga Edificios CMS:** Importación masiva de edificios, CTOs internas y ocupación de hilos para Crecimiento Vertical (CV). | `VALIDATED` |
| [transferencias-cargar_archivo_sap_materiales_po.md](transferencias-cargar_archivo_sap_materiales_po.md) | `FL-FIJ-RT-CARGARSAPMATPO` | `/cargarSapMatPO` | **Precios Unitarios SAP:** Actualización masiva de precios unitarios de materiales de POs y recálculo de costos de obra. | `VALIDATED` |
| [transferencias-transferencia_siom.md](transferencias-transferencia_siom.md) | `FL-FIJ-RT-CARGAROSSIOM` | `/cargarOSSIOM` | **Sincronización SIOM:** Ingesta de avance de órdenes SIOM, filtro jerárquico de avance (`id_archivo > id_siom`) y actualización masiva. | `VALIDATED` |
| [flujo_integracion_sirope_ws.md](flujo_integracion_sirope_ws.md) | `FLUJO-FIJ-SIROPE` | `POST /sendlmcm` / SOAP | **Integración SIROPE:** Especificación protocolar WSDL/SOAP para alta de OTs de fibra/coaxial y recepción de listas de materiales. | `VALIDATED` |

---

### 3.2 Subflujos Atómicos del Pipeline Off-Line (`transferencia_actualizar_reportes_offline/`)

| N° Lote | Archivo Subflujo | Endpoint AJAX | Dataset / Archivo Involucrado | Progreso |
|:---:|---|---|---|:---:|
| 01 | [subflujo_01_procesar_file_postes.md](transferencia_actualizar_reportes_offline/subflujo_01_procesar_file_postes.md) | `/procesarFilePostes` | `5_Postes_Tipo_x_OT-*.csv` | 1% |
| 02 | [subflujo_02_subir_archivo_acometida.md](transferencia_actualizar_reportes_offline/subflujo_02_subir_archivo_acometida.md) | `/subirArchivoAcometida` | `Acometida-*.csv` | 5% |
| 03 | [subflujo_03_subir_archivo_cto_externo.md](transferencia_actualizar_reportes_offline/subflujo_03_subir_archivo_cto_externo.md) | `/subirArchivoCtoExterno` | `CTO_EXTERNO-*.csv` | 10% |
| 04 | [subflujo_04_subir_archivo_cto_dentro.md](transferencia_actualizar_reportes_offline/subflujo_04_subir_archivo_cto_dentro.md) | `/subirArchivoCtoDentro` | `CTO_INTERNO-*.csv` | 15% |
| 05 | [subflujo_05_subir_archivo_cableado_pkp.md](transferencia_actualizar_reportes_offline/subflujo_05_subir_archivo_cableado_pkp.md) | `/subirArchivoCableadoPkp` | `CABLEADO_PKP-*.csv` | 20% |
| 06 | [subflujo_06_procesar_file_camaras.md](transferencia_actualizar_reportes_offline/subflujo_06_procesar_file_camaras.md) | `/procesarFileCamaras` | `6_Camaras_Tipo_x_OT-*.csv` | 25% |
| 07 | [subflujo_07_procesar_file_ductos.md](transferencia_actualizar_reportes_offline/subflujo_07_procesar_file_ductos.md) | `/procesarFileDuctos` | `7_Ductos_Tipo_x_OT-*.csv` | 30% |
| 08 | [subflujo_08_procesar_file_cto_construido.md](transferencia_actualizar_reportes_offline/subflujo_08_procesar_file_cto_construido.md) | `/procesarFileCtoConstruido` | `CTO_CONSTRUIDO-*.csv` | 35% |
| 09 | [subflujo_09_procesar_file_ot.md](transferencia_actualizar_reportes_offline/subflujo_09_procesar_file_ot.md) | `/procesarFileOT` | `Listado_OT_Itemplan_vers2-*.csv` | 40% |
| 10 | [subflujo_10_procesar_file_uips.md](transferencia_actualizar_reportes_offline/subflujo_10_procesar_file_uips.md) | `/procesarFileUips` | `UIPS_FTTX_CUADRA-*.csv` | 45% |
| 11 | [subflujo_11_carga_edificio.md](transferencia_actualizar_reportes_offline/subflujo_11_carga_edificio.md) | `/cargaEdificio` | `CTOS_EDIFICIOS-*.csv` | 50% |
| 12 | [subflujo_12_up7.md](transferencia_actualizar_reportes_offline/subflujo_12_up7.md) | `/up7` | Consolidación Base PlanObra | 55% |
| 13 | [subflujo_13_up9.md](transferencia_actualizar_reportes_offline/subflujo_13_up9.md) | `/up9` | Detalleplan Bloque 1 | 60% |
| 14 | [subflujo_14_up10.md](transferencia_actualizar_reportes_offline/subflujo_14_up10.md) | `/up10` | Detalleplan Bloques 2 y 3 | 65% |
| 15 | [subflujo_15_up20.md](transferencia_actualizar_reportes_offline/subflujo_15_up20.md) | `/up20` | Dataset Maestro PlanObra CSV | 70% |
| 16 | [subflujo_16_carga_mo.md](transferencia_actualizar_reportes_offline/subflujo_16_carga_mo.md) | `/cargaMo` | Consolidación Mano de Obra (MO) | 75% |
| 17 | [subflujo_17_carga_mat.md](transferencia_actualizar_reportes_offline/subflujo_17_carga_mat.md) | `/cargaMat` | Consolidación Materiales (MAT) | 80% |
| 18 | [subflujo_18_carga_mat_pan.md](transferencia_actualizar_reportes_offline/subflujo_18_carga_mat_pan.md) | `/cargaMatPan` | Consolidación Materiales PangeaCo | 85% |
| 19 | [subflujo_19_get_carga_mo_pangeaco.md](transferencia_actualizar_reportes_offline/subflujo_19_get_carga_mo_pangeaco.md) | `/getCargaMoPangeaco` | Consolidación Mano de Obra PangeaCo | 90% |
| 20 | [subflujo_20_rep_diag_pep_sisego.md](transferencia_actualizar_reportes_offline/subflujo_20_rep_diag_pep_sisego.md) | `/repDiagPEPSisego` | Diagnóstico PEP Sisego | 95% |
| 21 | [subflujo_21_update_reservas.md](transferencia_actualizar_reportes_offline/subflujo_21_update_reservas.md) | `/updateReservas` | Cierre Transaccional y Reservas SAP | 100% |

---

## 4. Diagrama de Arquitectura Topológica del Módulo

```mermaid
flowchart TD
    subgraph CLIENTE_WEB["Capa de Presentación Web (Consolas Operativas)"]
        UI_SAP["Consola SAP Fija V2<br>(/sapfiv2)"]
        UI_RELOAD["Consola Reportes Off-Line<br>(/reloadAllReport)"]
        UI_OC["Carga SAP OC<br>(/cargaArchivoSapOC)"]
        UI_RPA["Trazabilidad RPA<br>(/getMasiveTrazabilidadRPA)"]
        UI_SIOM["Carga SIOM<br>(/cargarOSSIOM)"]
        UI_CMS["Carga CMS Edificios<br>(/cargarCMS)"]
    end

    subgraph BACKEND_ORQUESTADOR["Servicios Backend de Orquestación (PHP CodeIgniter / Genesis Spring Boot)"]
        C_SAP["C_tranferencia_sap_fija_v2<br>(SJ1, SJ2, upPFV2, reParalizacion)"]
        C_RELOAD["C_tranferencia_wu_reload_reports<br>(Pipeline 21 Lotes)"]
        C_OC["C_carga_archivo_sap_oc"]
        C_RPA["C_carga_archivo_trazabilidad_rpa_oc"]
        C_SIOM["C_cargar_archivo_os_siom"]
        C_CMS["C_cargar_archivo_cms"]
    end

    subgraph PERSISTENCIA["Bases de Datos Relacionales (PlanObra / Aurora MySQL)"]
        T_SAP["sap_fija / sap_detalle"]
        T_LOG_WU["log_tranferencia_wu"]
        T_SIGO["log_sigoplus"]
        T_SIOM["siom_obra / archivo_os_siom"]
        T_CMS["a_carga_ftp_edificios_cms"]
        T_RPA["solicitud_orden_compra / log_trazabilidad_solicitud_oc"]
        T_REP["Tablas Consolidadas / Datasets CSV"]
    end

    subgraph INTERFACES_EXTERNAS["Plataformas Externas e Integraciones"]
        EXT_SAP["SAP ERP (Presupuesto / OCs)"]
        EXT_SIOM["SIOM (Órdenes de Servicio Campo)"]
        EXT_SIGOPLUS["SIGOPLUS / SMART (recibir_par_masivo.php)"]
        EXT_SIROPE["SIROPE (WSDL SOAP / SFTP Materiales)"]
        EXT_RPA["Robots RPA (Certificación / OCs)"]
    end

    UI_SAP --> C_SAP
    UI_RELOAD --> C_RELOAD
    UI_OC --> C_OC
    UI_RPA --> C_RPA
    UI_SIOM --> C_SIOM
    UI_CMS --> C_CMS

    C_SAP --> T_SAP
    C_SAP --> T_LOG_WU
    C_SAP --> T_SIGO
    C_SAP --> EXT_SIGOPLUS
    C_SAP --> EXT_SAP

    C_RELOAD --> T_REP
    C_RELOAD --> EXT_SIROPE

    C_SIOM --> T_SIOM
    C_SIOM --> EXT_SIOM

    C_CMS --> T_CMS
    C_OC --> T_RPA
    C_RPA --> T_RPA
    C_RPA --> EXT_RPA
```

---

## 5. Reglas de Negocio Transversales (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Toda ingesta masiva, procesamiento de archivo o renotificación externa debe asentar un registro en su respectiva bitácora (`log_tranferencia_wu`, `log_sigoplus`, `log_tramas_estados_siom`, `log_registro_archivos_ot` o `log_trazabilidad_solicitud_oc`).
* **RN-GLO-002 (Control de Sesión y Autenticación RBAC):** Ninguna operación transaccional puede invocarse sin sesión corporativa activa y validación estricta del ID de permiso asignado al perfil del usuario.
* **RN-FIJ-001 (Consistencia de Presupuesto SAP y Compromisos de Obra):** Los datos contables importados prevalecen como la Fuente Única de Verdad económica para la emisión de Órdenes de Compra y desbloqueo de fondos en PlanObra.

---

## 6. Desacoplamiento de Capacidades Funcionales (Historias de Usuario)

| Código HU | Título de la Capacidad | Tipo de Capacidad | Rol Primario | Complejidad |
|:---|:---|:---:|:---:|:---:|
| `HU-FIJ-TRF-001` | Sincronización Batch de Reportes y Módulos Off-Line | Backend / Batch | Administrador | Alta |
| `HU-FIJ-TRF-002` | Ingesta Masiva y Trazabilidad SAP Materiales y OC | Fullstack | Gestor Transferencias | Media |
| `HU-FIJ-TRF-003` | Carga de Datos CMS y Conciliación PangeaCo | Backend | Validador PangeaCo | Media |

---

## 7. Matriz de Excepciones y Códigos de Error (SSOT)

| Escenario Operativo | Código MSG | Causa Raíz de Negocio | Severidad | Acción de Mitigación |
|:---|:---:|:---|:---:|:---|
| **Lote Batch Corrupto** | `MSG-TRF-001` | Estructura de archivo tabulado no coincide con plantilla esperada | Error | Rechazar lote y emitir notificación SweetAlert |
| **Fallo en Conexión SFTP SIROPE** | `MSG-TRF-002` | Servidor SFTP remoto no responde tras reintentos exponenciales | Crítica | Activar bypass operativo y encolar reproceso |
| **Permiso RBAC Insuficiente** | `MSG-TRF-003` | Usuario carece de autorización en tabla de permisos | Bloqueante | Denegar transacción y registrar log de seguridad |

---

## 8. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificación |
|:---:|:---:|:---|:---|
| `1.0.0` | 2026-10-14 | Analista de Procesos | Levantamiento inicial de arquitectura y orquestación de transferencias. |
| `2.0.0` | 2026-11-03 | Antigravity AI / CoE | Estandarización a 8 secciones canónicas Docs-as-Code y gobierno Poka-Yoke. |
