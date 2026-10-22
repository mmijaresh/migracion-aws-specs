---
flow_id: "FL-FIJ-PADRE-230"
name: "Flujo Maestro Orquestador - Módulo de Cotizaciones"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "VALIDATED"
parent_flow: "NONE"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-033-01"
    - "HU-FIJ-033-02"
    - "HU-FIJ-033-03"
    - "HU-FIJ-033-04"
    - "HU-FIJ-035"
    - "HU-FIJ-036"
    - "HU-FIJ-037"
    - "HU-FIJ-038-01"
    - "HU-FIJ-038-02"
    - "HU-FIJ-038-03"
    - "HU-FIJ-038-04"
    - "HU-FIJ-038-05"
    - "HU-FIJ-038-06"
    - "HU-FIJ-039"
    - "HU-FIJ-040-01"
    - "HU-FIJ-040-02"
    - "HU-FIJ-040-03"
    - "HU-FIJ-040-04"
    - "HU-FIJ-040-05"
    - "HU-FIJ-041"
    - "HU-FIJ-042-01"
    - "HU-FIJ-042-02"
    - "HU-FIJ-042-03"
    - "HU-FIJ-042-04"
    - "HU-FIJ-042-05"
    - "HU-FIJ-043"
    - "HU-FIJ-044-01"
    - "HU-FIJ-044-02"
    - "HU-FIJ-044-03"
    - "HU-FIJ-044-04"
child_flows:
  - "bandeja_cotizacion_pin_sisego.md"
  - "cotizacion-bandeja_consulta_cotizacion_individual.md"
  - "cotizacion-bandeja_espera.md"
  - "cotizacion-bandeja_validacion_cotizacion_sisegos.md"
  - "cotizacion-carga_archivo_robot.md"
  - "cotizacion-consulta_cotizacion_red.md"
  - "cotizacion-registro_cotizacion_red.md"
  - "cotizacion-reporte_robot.md"
  - "cotizacion-validar_cotizacion_red.md"
  - "mayorista.md"
  - "sisegos-consultar_cotizacion.md"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-013"
  - "RN-FIJ-015"
  - "RN-FIJ-016"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
  - "RN-FIJ-019"
  - "RN-FIJ-020"
  - "RN-FIJ-026"
---

# Flujo Maestro Orquestador: Módulo de Cotizaciones (`FL-FIJ-PADRE-230`)

> **Identificador del Flujo:** `FL-FIJ-PADRE-230`  
> **Tipo de Documento:** Flujo Maestro Orquestador / Índice Técnico SSOT  
> **Dominio de Negocio:** `fija` (Red Fija - Planta Externa, B2B Sisegos y Mayorista)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Módulo:** `2` (Módulo Paquetizado) | **Permiso Padre:** `230` (`Cotización`)  
> **Alcance de la Carpeta:** 11 Especificaciones Raíz Activas + 24 Subflujos Atómicos en 5 Carpetas (35 Documentos Oficiales)  
> **Nota de Alcance Especial:** El archivo `sisegos.md` representa el flujo macro global de Sisegos y está excluido de la descomposición atómica actual para ser completado integralmente en una etapa posterior.  
> **Estado:** `VALIDATED (Índice Maestro Oficial Canónico)`  

---

## 1. Propósito, Arquitectura y Mapa Mental del Dominio de Cotización

El presente documento actúa como el **Índice Maestro, Guía Operacional y Fuente Única de Verdad (SSOT)** para todos los procesos de cotización técnica y económica, validación presupuestal, auditoría documental, ingesta masiva de facilidades de red y derivación resolutiva contenidos en la carpeta `02_contexto/flujos/fija/despliegue_fija/cotizacion/`.

### 1.1 Mapa de Capacidades por Familias Operativas
El subsistema de cotización se organiza en **4 Familias Funcionales**:

1. **Familia 1: Ciclo de Cotizaciones de Red Fija (Registro, Consulta y Validación con Pase a Compras):**
   - **Registro y Liquidación:** Captura de partidas de Mano de Obra (MO) y Materiales (MAT) por la Empresa Colaboradora (EECC), carga de expedientes y sustentos en `/reCoti`.
   - **Auditoría y Validación:** Fiscalización de expedientes y dictamen resolutivo por el Gestor TDP en `/valCoti` (Aprobación con pase downstream a compras SAP, Devolución con motivo para subsanación o Rechazo/Cancelación de obra).
   - **Monitoreo y Consulta:** Visor consolidado multicriterio de cotizaciones de red en `/bandejaCotizacionRed`.
2. **Familia 2: Cotizaciones Sisegos y Clientes B2B (PIN Sisego, Consulta Dinámica y Validación):**
   - **Bandeja PIN Sisego:** Gestión operativa de cotizaciones B2B, reasignación territorial de centrales MDF, rechazo con sincronización a Sisego y control de bandera robot en `/getBandejaCotizacionIndividual`.
   - **Consulta Dinámica Sisegos:** Inspección de ficha técnica/comercial, auditoría del historial de movimientos y descarga de expedientes KMZ/ZIP en `/getConsultaCotizacionInd`.
   - **Bandeja de Validación Sisegos:** Fiscalización especializada y dictamen de cotizaciones Sisego en `/getBandejaValidCotizacion`.
3. **Familia 3: Automatización RPA y Carga de Facilidades de Red:**
   - **Ingesta Multimodal Robot:** Ingesta masiva de Cajas Terminales Ópticas (CTO exteriores y en edificaciones), Reservas de Fibra Óptica, Estaciones Base Celular (EBC) y consolidación Smart Robot en `/getCargaArchivoRobot`.
   - **Reporte Robot RPA:** Auditoría y consola de monitoreo de ejecuciones robotizadas en `/getReporteRobot`.
4. **Familia 4: Casos Especiales, Monitoreo Preventivo y Clientes Mayoristas:**
   - **Obras en Espera:** Bandeja de contingencia y reasignación de obras estancadas en espera de cotización en `/getBandejaEspera`.
   - **Consulta Individual Unificada:** Visor y trazabilidad de cotizaciones individuales en `/consultaItemfaultCoti`.
   - **Validación Mayorista PEX:** Dictamen de viabilidad para obras de infraestructura mayorista en `/getValidarCotizacionPex`.

---

## 2. Matriz Maestra de Permisos DB, Roles RBAC y Rutas

La siguiente tabla unifica la gobernanza de accesos, vinculando el ID de permiso de base de datos con los perfiles autorizados en el catálogo maestro (`catalogo_maestro_fija.json`):

| Permiso DB | Nombre del Permiso en BD | Ruta Endpoint AJAX | Controlador Backend Resuelto | Perfiles Autorizados (SSOT) |
|:---:|---|---|---|---|
| **114** | Registro de Cotizacion RED | `/reCoti`<br>`/Cotizacion/buscar`<br>`/insertEviCoti`<br>`/sendToEC`<br>`/sendCoti`<br>`/Cotizacion/historico` | `cf_cotizacion/C_registro_cotizacion.php` | `4` (ADMINISTRADOR)<br>`19` (EECC DISENO)<br>`92` (GESTOR DE OBRA)<br>`101` (SOPORTE)<br>`124` (TERRITORIO_PEX_GESTOR)<br>`126` (TERRITORIO_INGENIERIA_SOPORTE)<br>`127` (TERRITORIO_INGENIERIA_CONTRATAS)<br>`132` (TERRITORIO_INGENIERIA_JEFE)<br>`145` (TERRITORIO_INGENIERIA_GESTOR) |
| **115** | Validar Cotizacion RED | `/valCoti`<br>`/valCoti/evidencias`<br>`/validarCotizacion` | `cf_cotizacion/C_validar_cotizacion.php` | `4` (ADMINISTRADOR)<br>`92` (GESTOR DE OBRA)<br>`96` (VALIDADOR DE OBRA)<br>`101` (SOPORTE)<br>`104` (DESPLIEGUE_APAGADOS_GESTOR)<br>`106` (DESPLIEGUE_SOPORTE)<br>`110` (DESPLIEGUE_REDES_GESTOR)<br>`126` (TERRITORIO_INGENIERIA_SOPORTE)<br>`132` (TERRITORIO_INGENIERIA_JEFE) |
| **182** | Bandeja Cotización Sisegos | `/getBandejaCotizacionIndividual`<br>`/updateEmpresaColab`<br>`/rechazarCotizacionSisego`<br>`/cambiarFlgRobotCoti` | `cf_cotizacion/C_bandeja_cotizacion_individual.php` | `4` (ADMINISTRADOR)<br>`10` (GESTOR VIP)<br>`35` (CONSULTOR COTIZACIONES)<br>`83` (GESTOR B2B)<br>`86` (GESTOR EECC PEXT)<br>`101` (SOPORTE)<br>`111` (IMPLANTACION_SISEGOS_GESTOR)<br>`126` (TERRITORIO_INGENIERIA_SOPORTE)<br>`131` (TERRITORIO_INGENIERIA_SISEGOS_GESTOR) |
| **185** | Consultar Cotización Sisegos | `/getConsultaCotizacionInd`<br>`/filtrarTablaConsultaCotizacion`<br>`/getDataDetalleCotizacionSisego`<br>`/getLogCotizacionInd`<br>`/zipArchivosForm` | `cf_cotizacion/C_consulta_cotizacion_individual.php` | `4` (ADMINISTRADOR)<br>`10` (GESTOR VIP)<br>`19` (EECC DISENO)<br>`35` (CONSULTOR COTIZACIONES)<br>`83` (GESTOR B2B)<br>`92` (GESTOR DE OBRA)<br>`101` (SOPORTE)<br>`126` (TERRITORIO_INGENIERIA_SOPORTE)<br>`131` (TERRITORIO_INGENIERIA_SISEGOS_GESTOR) |
| **187** | Bandeja Validación Cotización Sisegos | `/getBandejaValidCotizacion` | `cf_cotizacion/C_bandeja_valid_cotizacion.php` | `4` (ADMINISTRADOR)<br>`92` (GESTOR DE OBRA)<br>`96` (VALIDADOR DE OBRA)<br>`101` (SOPORTE)<br>`126` (TERRITORIO_INGENIERIA_SOPORTE)<br>`131` (TERRITORIO_INGENIERIA_SISEGOS_GESTOR)<br>`132` (TERRITORIO_INGENIERIA_JEFE) |
| **265** | Bandeja Cotizacion | `/consultaItemfaultCoti` | `cf_cotizacion/C_bandeja_cotizacion_individual.php` | `101` (SOPORTE)<br>`149` (TI_SOPORTE) |
| **291** | Carga Cto - Robot | `/getCargaArchivoRobot`<br>`/insertCtoCotizacion`<br>`/insertReservasCotizacion`<br>`/insertEbcCotizacion`<br>`/insertCtoCotizacionEdif`<br>`/insert_smart_cto`<br>`/procesarDataCMS` | `cf_cotizacion/C_carga_archivo_robot.php` | `3` (TELEFONICA)<br>`4` (ADMINISTRADOR)<br>`35` (CONSULTOR COTIZACIONES)<br>`126` (TERRITORIO_INGENIERIA_SOPORTE)<br>`132` (TERRITORIO_INGENIERIA_JEFE)<br>`145` (TERRITORIO_INGENIERIA_GESTOR) |
| **295** | Bandeja Espera Cotizacion | `/getBandejaEspera` | `cf_cotizacion/C_bandeja_espera.php` | `4` (ADMINISTRADOR)<br>`86` (GESTOR EECC PEXT)<br>`101` (SOPORTE)<br>`104` (DESPLIEGUE_APAGADOS_GESTOR)<br>`106` (DESPLIEGUE_SOPORTE)<br>`149` (TI_SOPORTE) |
| **323** | Reporte Robot Cotización | `/getReporteRobot` | `cf_cotizacion/C_reporte_robot.php` | `4` (ADMINISTRADOR)<br>`16` (TELEFONICA DUO)<br>`101` (SOPORTE)<br>`106` (DESPLIEGUE_SOPORTE)<br>`126` (TERRITORIO_INGENIERIA_SOPORTE)<br>`132` (TERRITORIO_INGENIERIA_JEFE) |
| **420** | Validar Cotización Mayorista | `/getValidarCotizacionPex` | `cf_cotizacion/C_validar_cotizacion_pex.php` | `4` (ADMINISTRADOR)<br>`92` (GESTOR DE OBRA)<br>`96` (VALIDADOR DE OBRA)<br>`101` (SOPORTE)<br>`113` (MAYORISTA_GESTOR)<br>`126` (TERRITORIO_INGENIERIA_SOPORTE) |
| **432** | Consulta Cotizacion RED | `/bandejaCotizacionRed` | `cf_cotizacion/C_bandeja_cotizacion_red.php` | `4` (ADMINISTRADOR)<br>`92` (GESTOR DE OBRA)<br>`101` (SOPORTE)<br>`104` (DESPLIEGUE_APAGADOS_GESTOR)<br>`114` (OYM_CENTROLIMA_GESTOR)<br>`126` (TERRITORIO_INGENIERIA_SOPORTE)<br>`131` (TERRITORIO_INGENIERIA_SISEGOS_GESTOR) |
| **100** | Gestión Obras Sisegos *(Excluido)* | `/sisegos` | `cf_cotizacion/C_bandeja_cotizacion_individual.php` | Macro-flujo global Sisegos *(En reserva para futura especificación)* |

---

## 3. Índice Maestro de Especificaciones Técnicas (Catálogo 1:1)

### 3.1 Flujos Orquestadores y Especificaciones Raíz de la Carpeta `cotizacion/`

| Archivo de Especificación | Flow ID | Permiso DB | Ruta Endpoint Principal | Historias Hijas Vinculadas | Alcance Operacional y Función Principal | Estado |
|---|---|:---:|---|---|---|:---:|
| [bandeja_cotizacion_pin_sisego.md](bandeja_cotizacion_pin_sisego.md) | `FL-FIJ-RT-GETBANDEJACOTIZACIONINDIVIDUAL` | `182` | `/getBandejaCotizacionIndividual` | `HU-FIJ-033-01` .. `04` | **Orquestador PIN Sisego:** Consulta multicriterio, reasignación territorial de centrales, rechazo con sincronización a Sisego y bandera robot. | `IN_REVIEW` |
| [cotizacion-bandeja_consulta_cotizacion_individual.md](cotizacion-bandeja_consulta_cotizacion_individual.md) | `FL-FIJ-RT-CONSULTAITEMFAULTCOTI` | `265` | `/consultaItemfaultCoti` | `HU-FIJ-035` | **Consulta Cotización Individual:** Consola unificada de filtros y visor de estado de cotizaciones individuales Sisego y Red. | `IN_REVIEW` |
| [cotizacion-bandeja_espera.md](cotizacion-bandeja_espera.md) | `FL-FIJ-RT-GETBANDEJAESPERA` | `295` | `/getBandejaEspera` | `HU-FIJ-036` | **Obras en Espera:** Monitoreo, alertas preventivas por vencimiento y reasignación de contratistas en proyectos estancados. | `IN_REVIEW` |
| [cotizacion-bandeja_validacion_cotizacion_sisegos.md](cotizacion-bandeja_validacion_cotizacion_sisegos.md) | `FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION` | `187` | `/getBandejaValidCotizacion` | `HU-FIJ-037` | **Validación Cotización Sisegos:** Bandeja de revisión técnica, aprobación y observación de propuestas remitidas por EECC para Sisego. | `IN_REVIEW` |
| [cotizacion-carga_archivo_robot.md](cotizacion-carga_archivo_robot.md) | `FL-FIJ-RT-GETCARGAARCHIVOROBOT` | `291` | `/getCargaArchivoRobot` | `HU-FIJ-038-01` .. `06` | **Orquestador Carga Robot V2:** Ingesta multimodal masiva de CTO Exterior, Reservas FO, EBC, CTO Edificios, Smart Robot y factor CMS. | `IN_REVIEW` |
| [cotizacion-consulta_cotizacion_red.md](cotizacion-consulta_cotizacion_red.md) | `FL-FIJ-RT-BANDEJACOTIZACIONRED` | `432` | `/bandejaCotizacionRed` | `HU-FIJ-039` | **Consulta Cotización RED:** Visor general de expedientes, exportación multiformato y auditoría de estado en obras de Red Fija. | `IN_REVIEW` |
| [cotizacion-registro_cotizacion_red.md](cotizacion-registro_cotizacion_red.md) | `FL-FIJ-RT-RECOTI` | `114` | `/reCoti` | `HU-FIJ-040-01` .. `05` | **Orquestador Registro Cotización RED:** Consulta de cartera, imputación de costos MO/MAT, derivación a contrata, despacho a validación e histórico. | `IN_REVIEW` |
| [cotizacion-reporte_robot.md](cotizacion-reporte_robot.md) | `FL-FIJ-RT-GETREPORTEROBOT` | `323` | `/getReporteRobot` | `HU-FIJ-041` | **Reporte Robot Cotización:** Consola de monitoreo de ejecuciones RPA, quiebres de procesamiento y métricas de ingesta. | `IN_REVIEW` |
| [cotizacion-validar_cotizacion_red.md](cotizacion-validar_cotizacion_red.md) | `FL-FIJ-RT-VALCOTI` | `115` | `/valCoti` | `HU-FIJ-042-01` .. `05` | **Orquestador Validación Cotización RED:** Dictamen formal, auditoría de sustentos, aprobación con pase a compras SAP, devolución y rechazo. | `IN_REVIEW` |
| [mayorista.md](mayorista.md) | `FL-FIJ-RT-GETVALIDARCOTIZACIONPEX` | `420` | `/getValidarCotizacionPex` | `HU-FIJ-043` | **Cotización Mayorista PEX:** Bandeja y circuito de fiscalización técnica para proyectos mayoristas de despliegue exterior PEX. | `IN_REVIEW` |
| [sisegos-consultar_cotizacion.md](sisegos-consultar_cotizacion.md) | `FL-FIJ-RT-GETCONSULTACOTIZACIONIND` | `185` | `/getConsultaCotizacionInd` | `HU-FIJ-044-01` .. `04` | **Orquestador Consulta Sisegos:** Grilla dinámica, inspección de ficha técnica/comercial, bitácora de rechazos y descarga de expediente ZIP/KMZ. | `IN_REVIEW` |
| [sisegos.md](sisegos.md) *(Excluido)* | `FL-FIJ-RT-SISEGOS` | `100` | `/sisegos` | `HU-FIJ-045` | **Flujo Macro Sisegos (En Reserva):** Especificación integral de Sisegos excluida de la atomización actual por requerimiento de negocio. | `EXCLUDED` |

---

### 3.2 Subflujos Atómicos por Familias Operativas Especializadas

#### 3.2.1 Carpeta `validar_cotizacion_red/` (Orquestado por `cotizacion-validar_cotizacion_red.md`)
| N° | Archivo Subflujo | Endpoint AJAX | Historia Jira | Propósito Operacional |
|:---:|---|---|:---:|---|
| 01 | [subflujo_01_consulta_filtrado_bandeja_validacion.md](validar_cotizacion_red/subflujo_01_consulta_filtrado_bandeja_validacion.md) | `/valCoti` | `HU-FIJ-042-01` | Grilla canónica de 14 columnas DataTables con filtros en cascada para expedientes pendientes de validación. |
| 02 | [subflujo_02_auditoria_descarga_expediente_evidencias.md](validar_cotizacion_red/subflujo_02_auditoria_descarga_expediente_evidencias.md) | `/valCoti/evidencias` | `HU-FIJ-042-02` | Descarga de expedientes PDF/ZIP y visor condicional de Costos por UIP para emergencias. |
| 03 | [subflujo_03_aprobacion_cotizacion_emision_oc_sap.md](validar_cotizacion_red/subflujo_03_aprobacion_cotizacion_emision_oc_sap.md) | `/validarCotizacion` (accion=1) | `HU-FIJ-042-03` | Dictamen de aprobación irreversible, validación presupuestal y pase downstream a compras SAP. |
| 04 | [subflujo_04_devolucion_cotizacion_subsanacion_eecc.md](validar_cotizacion_red/subflujo_04_devolucion_cotizacion_subsanacion_eecc.md) | `/validarCotizacion` (accion=3) | `HU-FIJ-042-04` | Retorno de expediente a contrata con captura obligatoria de motivo (máx. 500 caracteres) hacia `/reCoti`. |
| 05 | [subflujo_05_rechazo_definitivo_cancelacion_obra.md](validar_cotizacion_red/subflujo_05_rechazo_definitivo_cancelacion_obra.md) | `/validarCotizacion` (accion=2) | `HU-FIJ-042-05` | Desestimación terminal con motivo obligatorio, cancelación de obra (`idEstadoPlan = 6`) y cierre de ciclo. |

#### 3.2.2 Carpeta `registro_cotizacion_red/` (Orquestado por `cotizacion-registro_cotizacion_red.md`)
| N° | Archivo Subflujo | Endpoint AJAX | Historia Jira | Propósito Operacional |
|:---:|---|---|:---:|---|
| 01 | [subflujo_01_consulta_grilla_cotizaciones_red.md](registro_cotizacion_red/subflujo_01_consulta_grilla_cotizaciones_red.md) | `/Cotizacion/buscar` | `HU-FIJ-040-01` | Grilla principal de cotizaciones registradas con filtros por estado, EECC, proyecto y fecha. |
| 02 | [subflujo_02_imputacion_costos_carga_evidencias.md](registro_cotizacion_red/subflujo_02_imputacion_costos_carga_evidencias.md) | `/insertEviCoti` | `HU-FIJ-040-02` | Captura de costos unitarios MO/MAT y subida multipart de archivos de sustento técnico. |
| 03 | [subflujo_03_derivacion_custodia_contrata.md](registro_cotizacion_red/subflujo_03_derivacion_custodia_contrata.md) | `/sendToEC` | `HU-FIJ-040-03` | Asignación y transferencia de custodia de cotización hacia la Empresa Colaboradora adjudicada. |
| 04 | [subflujo_04_despacho_bandeja_validacion.md](registro_cotizacion_red/subflujo_04_despacho_bandeja_validacion.md) | `/sendCoti` | `HU-FIJ-040-04` | Cierre de registro por la contrata y despacho formal del expediente hacia la bandeja `/valCoti`. |
| 05 | [subflujo_05_auditoria_historial_modal.md](registro_cotizacion_red/subflujo_05_auditoria_historial_modal.md) | `/Cotizacion/historico` | `HU-FIJ-040-05` | Visor modal de bitácora y auditoría cronológica de estados y observaciones de la cotización. |

#### 3.2.3 Carpeta `consultar_cotizacion_sisegos/` (Orquestado por `sisegos-consultar_cotizacion.md`)
| N° | Archivo Subflujo | Endpoint AJAX | Historia Jira | Propósito Operacional |
|:---:|---|---|:---:|---|
| 01 | [subflujo_01_consulta_filtrado_cotizaciones_sisego.md](consultar_cotizacion_sisegos/subflujo_01_consulta_filtrado_cotizaciones_sisego.md) | `/filtrarTablaConsultaCotizacion` | `HU-FIJ-044-01` | Consulta multicriterio con renderizado asíncrono y exportación de cotizaciones Sisego. |
| 02 | [subflujo_02_inspeccion_ficha_comercial_tecnica_cliente.md](consultar_cotizacion_sisegos/subflujo_02_inspeccion_ficha_comercial_tecnica_cliente.md) | `/getDataDetalleCotizacionSisego` | `HU-FIJ-044-02` | Ficha técnica y económica del cliente Sisego con desglose de materiales, facilidades y ruta. |
| 03 | [subflujo_03_auditoria_historial_movimientos_rechazos.md](consultar_cotizacion_sisegos/subflujo_03_auditoria_historial_movimientos_rechazos.md) | `/getLogCotizacionInd` | `HU-FIJ-044-03` | Auditoría cronológica de derivaciones, devoluciones y motivos de rechazo previos. |
| 04 | [subflujo_04_descarga_expediente_tecnico_kml_zip.md](consultar_cotizacion_sisegos/subflujo_04_descarga_expediente_tecnico_kml_zip.md) | `/zipArchivosForm` | `HU-FIJ-044-04` | Empaquetado y descarga masiva de archivos de diseño, planos y trazas KMZ en formato ZIP. |

#### 3.2.4 Carpeta `carga_archivo_robot/` (Orquestado por `cotizacion-carga_archivo_robot.md`)
| N° | Archivo Subflujo | Endpoint AJAX | Historia Jira | Propósito Operacional |
|:---:|---|---|:---:|---|
| 01 | [subflujo_01_ingesta_masiva_cto_exterior.md](carga_archivo_robot/subflujo_01_ingesta_masiva_cto_exterior.md) | `/insertCtoCotizacion` | `HU-FIJ-038-01` | Ingesta de planillas Excel de Cajas Terminales Ópticas exteriores (9 columnas canónicas). |
| 02 | [subflujo_02_ingesta_masiva_reservas_fo.md](carga_archivo_robot/subflujo_02_ingesta_masiva_reservas_fo.md) | `/insertReservasCotizacion` | `HU-FIJ-038-02` | Ingesta masiva de puntos de reserva de fibra óptica en cámaras y tramos troncales (7 columnas). |
| 03 | [subflujo_03_ingesta_masiva_estaciones_base_celular.md](carga_archivo_robot/subflujo_03_ingesta_masiva_estaciones_base_celular.md) | `/insertEbcCotizacion` | `HU-FIJ-038-03` | Ingesta de Estaciones Base Celular con demarcación territorial completa (10 columnas). |
| 04 | [subflujo_04_ingesta_masiva_cto_edificaciones.md](carga_archivo_robot/subflujo_04_ingesta_masiva_cto_edificaciones.md) | `/insertCtoCotizacionEdif` | `HU-FIJ-038-04` | Ingesta de terminales interiores y puntos de acceso para edificios multifamiliares (12 columnas). |
| 05 | [subflujo_05_ingesta_smart_robot_cto.md](carga_archivo_robot/subflujo_05_ingesta_smart_robot_cto.md) | `/insert_smart_cto` | `HU-FIJ-038-05` | Cruce inteligente y fusión de inventarios SIROPE y SMART en `a_carga_ftp_fusion`. |
| 06 | [subflujo_06_ingesta_masiva_cms_factor_porcentual.md](carga_archivo_robot/subflujo_06_ingesta_masiva_cms_factor_porcentual.md) | `/procesarDataCMS` | `HU-FIJ-038-06` | Ingesta de planillas CMS y parametrización interactiva de factores porcentuales de materiales. |

#### 3.2.5 Carpeta `bandeja_cotizacion_pin_sisego/` (Orquestado por `bandeja_cotizacion_pin_sisego.md`)
| N° | Archivo Subflujo | Endpoint AJAX | Historia Jira | Propósito Operacional |
|:---:|---|---|:---:|---|
| 01 | [subflujo_01_consulta_filtrado_cotizaciones_sisego.md](bandeja_cotizacion_pin_sisego/subflujo_01_consulta_filtrado_cotizaciones_sisego.md) | `/getBandejaCotizacionIndividual` | `HU-FIJ-033-01` | Consulta multicriterio de cotizaciones PIN Sisego con filtrado por estado y operador. |
| 02 | [subflujo_02_reasignacion_territorial_central_mdf.md](bandeja_cotizacion_pin_sisego/subflujo_02_reasignacion_territorial_central_mdf.md) | `/updateEmpresaColab` | `HU-FIJ-033-02` | Reasignación de empresa colaboradora y actualización de central telefónica / nodo MDF. |
| 03 | [subflujo_03_dictamen_rechazo_sincronizacion_sisego.md](bandeja_cotizacion_pin_sisego/subflujo_03_dictamen_rechazo_sincronizacion_sisego.md) | `/rechazarCotizacionSisego` | `HU-FIJ-033-03` | Dictamen de rechazo comercial con actualización de estado y sincronización al sistema Sisego. |
| 04 | [subflujo_04_gestion_bandera_robot_auditoria_tramas.md](bandeja_cotizacion_pin_sisego/subflujo_04_gestion_bandera_robot_auditoria_tramas.md) | `/cambiarFlgRobotCoti` | `HU-FIJ-033-04` | Conmutación de bandera robot (`flg_robot`) y auditoría de tramas de intercambio B2B. |

---

## 4. Diagrama de Arquitectura Topológica y Flujo E2E

```mermaid
flowchart TD
    subgraph UI_LAYER["Capa de Presentación Web (Consolas Operativas)"]
        UI_RECOTI["Registro Cotización RED<br>(/reCoti)"]
        UI_VALCOTI["Validación Cotización RED<br>(/valCoti)"]
        UI_SISEGO["Bandeja PIN Sisego<br>(/getBandejaCotizacionIndividual)"]
        UI_CONS_SIS["Consulta Cotización Sisegos<br>(/getConsultaCotizacionInd)"]
        UI_CARGA["Carga Masiva Robot V2<br>(/getCargaArchivoRobot)"]
        UI_ESPERA["Obras en Espera<br>(/getBandejaEspera)"]
        UI_MAYOR["Validación Mayorista PEX<br>(/getValidarCotizacionPex)"]
    end

    subgraph BACKEND_ORQUESTADOR["Servicios Backend de Orquestación (CodeIgniter / Spring Boot 3)"]
        C_RECOTI["C_registro_cotizacion.php"]
        C_VALCOTI["C_validar_cotizacion.php"]
        C_SISEGO["C_bandeja_cotizacion_individual.php"]
        C_CONS_SIS["C_consulta_cotizacion_individual.php"]
        C_CARGA["C_carga_archivo_robot.php"]
        C_ESPERA["C_bandeja_espera.php"]
        C_MAYOR["C_validar_cotizacion_pex.php"]
    end

    subgraph PERSISTENCIA["Bases de Datos Transaccionales (PlanObra / Aurora MySQL)"]
        T_PO["planobra<br>(idEstadoPlan: 8 Pre-Reg, 6 Cancelado)"]
        T_POC["planobra_cotizacion<br>(estado: 1..6, costo_mo, costo_mat)"]
        T_SISPO["sisego_planobra"]
        T_FTP["a_carga_ftp_cto / a_carga_ftp_fusion"]
        T_LOG["log_planobra"]
    end

    subgraph INTERFACES["Interfaces Externas y Procesos Downstream"]
        DOWNSTREAM_COMPRAS["Módulo Solicitudes OC / SAP ERP (Handoff)"]
        EXT_SISEGO["Sistema SISEGO Corporativo (Web Services)"]
        EXT_RPA["Bots RPA de Cotización Automática"]
    end

    %% Relaciones UI a Backend
    UI_RECOTI --> C_RECOTI
    UI_VALCOTI --> C_VALCOTI
    UI_SISEGO --> C_SISEGO
    UI_CONS_SIS --> C_CONS_SIS
    UI_CARGA --> C_CARGA
    UI_ESPERA --> C_ESPERA
    UI_MAYOR --> C_MAYOR

    %% Relaciones Backend a Persistencia
    C_RECOTI --> T_POC
    C_RECOTI --> T_PO
    C_VALCOTI --> T_POC
    C_VALCOTI --> T_PO
    C_VALCOTI --> T_LOG
    C_SISEGO --> T_SISPO
    C_SISEGO --> T_POC
    C_CONS_SIS --> T_SISPO
    C_CARGA --> T_FTP
    C_ESPERA --> T_PO
    C_MAYOR --> T_PO

    %% Relaciones con Sistemas Externos y Procesos Downstream
    C_VALCOTI -- "Deriva a Tramitación de Compras" --> DOWNSTREAM_COMPRAS
    C_SISEGO -- "Sincroniza Dictamen" --> EXT_SISEGO
    T_FTP -- "Alimenta Facilidades" --> EXT_RPA
    EXT_RPA -- "Ejecuta Cotizaciones" --> C_SISEGO
```

---

## 5. Máquinas de Estados y Entidades Físicas Transaccionales

### 5.1 Ciclo de Vida de la Cotización en `planobra_cotizacion`
| Estado (`estado`) | Etiqueta Canónica | Evento Disparador | Acción Siguiente Permitida |
|:---:|---|---|---|
| `'1'` | `PENDIENTE_ASIGNACION` | Alta de Itemplan en `Pre Registro` (`idEstadoPlan = 8`). | Derivación a Contrata (`/sendToEC`). |
| `'2'` | `EN_COTIZACION_EECC` | Expediente asignado a la Empresa Colaboradora. | Carga de costos MO/MAT y sustentos (`/insertEviCoti`). |
| `'3'` | `ENVIADO_VALIDACION` | Contrata envía propuesta económica (`/sendCoti`). | Auditoría por Gestor TDP en `/valCoti`. |
| `'4'` | `APROBADO_TDP` | Gestor aprueba cotización (`/validarCotizacion` acc=1). | Conmuta a fase de compras. Obra sale de bandeja. |
| `'5'` | `DEVUELTO_CONTRATA` | Gestor devuelve con motivo obligatorio (`/validarCotizacion` acc=3). | Expediente retorna a `/reCoti` para subsanación. |
| `'6'` | `RECHAZADO_CANCELADO` | Gestor rechaza con justificación (`/validarCotizacion` acc=2). | Transmuta obra a `Cancelado` (`planobra.idEstadoPlan = 6`). Fin de ciclo. |

### 5.2 Correspondencia con Estados Generales de Obra (`planobra.idEstadoPlan`)
- **`8` (Pre Registro):** Estado canónico durante todo el proceso de cotización previa. Permite edición, asignación, devolución y aprobación.
- **`3` (En Aprobación / Pre-Diseño):** Transición posterior a la aprobación de la cotización (`estado = 4`), donde el proyecto pasa a tramitación en el módulo de compras.
- **`6` (Cancelado):** Estado terminal asignado cuando la cotización es rechazada definitivamente (`estado = 6`), bloqueando cualquier reactivación técnica.

---

## 6. Auditoría de Trazabilidad hacia Historias de Usuario y Estado de Borradores

La siguiente tabla resume el estado de alineación entre los flujos documentados, las historias hijas asociadas (`child_stories`) y los borradores existentes en `04_borradores/`:

| Macro ID | Historias Hijas (`child_stories`) | Flujo Principal / Subflujo Origen | Estado Borrador en `04_borradores/` | Diagnóstico de Paridad SSOT |
|:---:|---|---|:---:|---|
| **HU-FIJ-033** | `HU-FIJ-033-01`<br>`HU-FIJ-033-02`<br>`HU-FIJ-033-03`<br>`HU-FIJ-033-04` | `bandeja_cotizacion_pin_sisego.md`<br>+ 4 subflujos en `bandeja_cotizacion_pin_sisego/` | Borrador Macro `HU-FIJ-033/` presente.<br>*Sub-borradores no creados aún.* | ✅ `child_stories` y `child_flows` alineados 1:1 en flujos.<br>⏳ Pendiente generación de micro-borradores atómicos. |
| **HU-FIJ-035** | `HU-FIJ-035` | `cotizacion-bandeja_consulta_cotizacion_individual.md` | ✅ `HU-FIJ-035/HU-FIJ-035-input.md` presente. | ✅ Conforme 1:1 (Flujo atómico y borrador sincronizados). |
| **HU-FIJ-036** | `HU-FIJ-036` | `cotizacion-bandeja_espera.md` | ✅ `HU-FIJ-036/HU-FIJ-036-input.md` presente. | ✅ Conforme 1:1 (Flujo atómico y borrador sincronizados). |
| **HU-FIJ-037** | `HU-FIJ-037` | `cotizacion-bandeja_validacion_cotizacion_sisegos.md` | ✅ `HU-FIJ-037/HU-FIJ-037-input.md` presente. | ✅ Conforme 1:1 (Flujo atómico y borrador sincronizados). |
| **HU-FIJ-038** | `HU-FIJ-038-01`<br>`HU-FIJ-038-02`<br>`HU-FIJ-038-03`<br>`HU-FIJ-038-04`<br>`HU-FIJ-038-05`<br>`HU-FIJ-038-06` | `cotizacion-carga_archivo_robot.md`<br>+ 6 subflujos en `carga_archivo_robot/` | Borrador Macro `HU-FIJ-038/` presente.<br>*Sub-borradores no creados aún.* | ✅ `child_stories` y `child_flows` alineados 1:1 en flujos.<br>⏳ Pendiente generación de micro-borradores atómicos. |
| **HU-FIJ-039** | `HU-FIJ-039` | `cotizacion-consulta_cotizacion_red.md` | ✅ `HU-FIJ-039/HU-FIJ-039-input.md` presente. | ✅ Conforme 1:1 (Flujo atómico y borrador sincronizados). |
| **HU-FIJ-040** | `HU-FIJ-040-01`<br>`HU-FIJ-040-02`<br>`HU-FIJ-040-03`<br>`HU-FIJ-040-04`<br>`HU-FIJ-040-05` | `cotizacion-registro_cotizacion_red.md`<br>+ 5 subflujos en `registro_cotizacion_red/` | Borrador Macro `HU-FIJ-040/` presente.<br>*Sub-borradores no creados aún.* | ✅ `child_stories` y `child_flows` alineados 1:1 en flujos.<br>⏳ Pendiente generación de micro-borradores atómicos. |
| **HU-FIJ-041** | `HU-FIJ-041` | `cotizacion-reporte_robot.md` | ✅ `HU-FIJ-041/HU-FIJ-041-input.md` presente. | ✅ Conforme 1:1 (Flujo atómico y borrador sincronizados). |
| **HU-FIJ-042** | `HU-FIJ-042-01`<br>`HU-FIJ-042-02`<br>`HU-FIJ-042-03`<br>`HU-FIJ-042-04`<br>`HU-FIJ-042-05` | `cotizacion-validar_cotizacion_red.md`<br>+ 5 subflujos en `validar_cotizacion_red/` | Borrador Macro `HU-FIJ-042/` presente.<br>*Sub-borradores no creados aún.* | ✅ `child_stories` y `child_flows` alineados 1:1 en flujos.<br>⏳ Pendiente generación de micro-borradores atómicos. |
| **HU-FIJ-043** | `HU-FIJ-043` | `mayorista.md` | ✅ `HU-FIJ-043/HU-FIJ-043-input.md` presente. | ✅ Conforme 1:1 (Flujo atómico y borrador sincronizados). |
| **HU-FIJ-044** | `HU-FIJ-044-01`<br>`HU-FIJ-044-02`<br>`HU-FIJ-044-03`<br>`HU-FIJ-044-04` | `sisegos-consultar_cotizacion.md`<br>+ 4 subflujos en `consultar_cotizacion_sisegos/` | Borrador Macro `HU-FIJ-044/` presente.<br>*Sub-borradores no creados aún.* | ✅ `child_stories` y `child_flows` alineados 1:1 en flujos.<br>⏳ Pendiente generación de micro-borradores atómicos. |
| **HU-FIJ-045** | `HU-FIJ-045` | `sisegos.md` | ✅ `HU-FIJ-045/HU-FIJ-045-input.md` presente. | ⚠️ **Excluido explícitamente:** Flujo macro completo de Sisegos reservado para desarrollo futuro. |

---

## 7. Próximos Pasos Recomendados

1. **Alineación de Borradores en `04_borradores/`:**
   - Para los flujos atómicos autónomos (`HU-FIJ-035`, `036`, `037`, `039`, `041`, `043`), los borradores ya se encuentran en paridad 1:1 con sus flujos.
   - Para los macro-flujos descompuestos (`HU-FIJ-033`, `038`, `040`, `042`, `044`), actualmente existen borradores monolíticos en `04_borradores/HU-FIJ-XXX/`. Cuando el usuario lo solicite, se podrá ejecutar el skill `crear-borradores-desde-flujos` para desglosarlos en carpetas de micro-historias atómicas (`04_borradores/HU-FIJ-042-01/`, etc.).
2. **Preservación de `sisegos.md`:**
   - Mantener intacto el archivo `sisegos.md` sin descomponer ni alterar hasta que se disponga de la especificación funcional completa de Sisegos.
