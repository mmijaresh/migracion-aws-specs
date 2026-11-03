---
flow_id: "FL-FIJ-DESP-001"
name: "Flujo de Despliegue Fija Maestro"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "APROBADO"
---

# Flujo de Despliegue Fija Maestro (`FL-FIJ-DESP-001`)

> **Identificador del Flujo:** `FL-FIJ-DESP-001`  
> **Categoría / Sección:** `Despliegue Fija Landing & Orquestador Sub-Rutas`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gestión operativa y control de los subflujos de Despliegue de Red Fija. Este flujo maestro proporciona una visión consolidada y acceso a todos los procesos relacionados con la cotización, crecimiento vertical, gestión integral, gestión de vales de reserva, obras públicas, reportes y transferencias dentro del dominio de Red Fija.

### 1.2 Alcance
Aplica a los analistas de gestión de Despliegue, supervisores de operaciones, administradores de finanzas y contratos, Empresas Colaboradoras (EECC) y módulos de soporte de Plan Obra 2.0.

---

## 2. Catálogo de Submódulos de Despliegue Fija

Esta sección lista los submódulos funcionales que componen la rama de Despliegue Fija, detallando su identificador de flujo, nombre descriptivo, ruta de acceso y el `permission_db_id` asociado para el control de acceso.

| Categoría | ID de Flujo | Nombre del Flujo | Ruta de Acceso | Permiso DB ID |
|:---|:---|:---|:---|:---:|
| **Cotización** | FL-FIJ-RT-GETBANDEJACOTIZACIONINDIVIDUAL | Flujo Oficial de Bandeja Cotización Sisegos | getBandejaCotizacionIndividual | 182 |
| **Cotización** | FL-FIJ-RT-CONSULTAITEMFAULTCOTI | Flujo Oficial de Bandeja Consulta Cotización Individual (Sisego/Red) | consultaItemfaultCoti | 265 |
| **Cotización** | FL-FIJ-RT-GETBANDEJAESPERA | Flujo Oficial de Bandeja Espera Cotización | getBandejaEspera | 295 |
| **Cotización** | FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION | Flujo Oficial de Bandeja Validación Cotización Sisegos | getBandejaValidCotizacion | 187 |
| **Cotización** | FL-FIJ-RT-GETCARGAARCHIVOROBOT | Flujo Oficial de Carga Cto - Robot V2 | getCargaArchivoRobot | 291 |
| **Cotización** | FL-FIJ-RT-BANDEJACOTIZACIONRED | Flujo Oficial de Consulta Cotización RED | bandejaCotizacionRed | 432 |
| **Cotización** | FL-FIJ-RT-RECOTI | Flujo Oficial de Registro de Cotización RED | reCoti | 114 |
| **Cotización** | FL-FIJ-RT-GETREPORTEROBOT | Flujo Oficial de Reporte Robot Cotización | getReporteRobot | 323 |
| **Cotización** | FL-FIJ-RT-VALCOTI | Flujo Oficial de Validar Cotización RED | valCoti | 115 |
| **Cotización** | FLUJO-FIJ-MAYORISTA | Flujo Oficial de Gestión de Obras de Mayorista | N/A | N/A |
| **Cotización** | FL-FIJ-RT-GETCONSULTACOTIZACIONIND | Flujo Oficial de Consultar Cotización Sisegos | getConsultaCotizacionInd | 185 |
| **Cotización** | FLUJO-FIJ-SISEGOS | Flujo Oficial de Gestión de Obras de Sisegos | N/A | N/A |
| **Crecimiento Vertical** | FLUJO-FIJ-EDIFICIOS | Flujo Oficial de Gestión de Obras de Cableado de Edificios | N/A | N/A |
| **Crecimiento Vertical** | FLUJO-CV-ACTUALIZACION-XY | Flujo Oficial de Actualización Masiva de Coordenadas XY - Crecimiento Vertical | cargarCoordXY | 349 |
| **Crecimiento Vertical** | FL-FIJ-RT-AGEDAEDI | Flujo Oficial de Agenda CV (Agenda de Edificios) | agendaEdi | 321 |
| **Crecimiento Vertical** | FL-FIJ-RT-GETBANDEJADISENOCV | Flujo Oficial de Bandeja CV Diseño | getBandejaDisenoCv | 183 |
| **Crecimiento Vertical** | FL-FIJ-RT-BANDEVCV | Flujo Oficial de Bandeja Devolución CV - Crecimiento Vertical | banDevCv | 324 |
| **Crecimiento Vertical** | FL-FIJ-RT-BANEDITCV | Flujo Oficial de Bandeja de Gestión de Edificios (Bandeja Edit CV) | banEditCV | 76 |
| **Crecimiento Vertical** | FL-FIJ-RT-BANDEJAIPMCV | Flujo Oficial de Bandeja ItemPlan Madre CV Integral | bandejaIPMCV | 346 |
| **Crecimiento Vertical** | FL-FIJ-RT-GETVALIDACIONREGGRAFCV | Flujo Oficial de Bandeja de Validación de Registros Gráficos CV | getValidacionRegGrafCv | 374 |
| **Crecimiento Vertical** | FL-FIJ-RT-GETROBOTPANWEBPO | Flujo Oficial de Cobertura CV (Robot Pangeo Web PO) | getRobotPanWebPo | 377 |
| **Crecimiento Vertical** | FL-FIJ-RT-REPORTECV | Flujo Oficial de Cuadro Mando Despliegue CV | reporteCV | 173 |
| **Crecimiento Vertical** | FL-FIJ-RT-REPORTEVR | Flujo Oficial de Estatus Vales de Reserva (VR) CV | reporteVR | 107 |
| **Crecimiento Vertical** | FL-FIJ-RT-GETPLANIFICACIONADMIN | Flujo Oficial de Gestionar Planificación CV | getPlanificacionAdmin | 274 |
| **Crecimiento Vertical** | FL-FIJ-RT-GETDESCARGAROBOTCV | Flujo Oficial de Pre-diseño Digital CV (Robot CV) | getDescargaRobotCv | 306 |
| **Crecimiento Vertical** | FL-FIJ-RT-EDITSUBPROCV | Flujo Oficial de Re-asignación EECC y Subproyecto CV | editSubproCV | 134 |
| **Crecimiento Vertical** | FL-FIJ-RT-REGCOTIZACIONESCVMASIVO | Flujo Oficial de Registro Masivo Cotizaciones CV | CV/Cotizaciones/masivo | 448 |
| **Crecimiento Vertical** | FL-FIJ-RT-GETBANDEJAREGCVNEGOCIO | Flujo Oficial de Registro CV Negocio | getBandejaRegCvNegocio | 69 |
| **Crecimiento Vertical** | FL-FIJ-RT-REGGRAFCV | Flujo Oficial de Registro Gráfico CV | regGrafCV | 344 |
| **Crecimiento Vertical** | FL-FIJ-RT-REGIPMCVINTEGRAL | Flujo Oficial de Registro ItemPlan Madre CV Integral | regIPMCVIntegral | 347 |
| **Crecimiento Vertical** | FL-FIJ-RT-GETREGCVMASIVO | Flujo Oficial de Registro Itemplan Masivo CV | getRegCvMasivo | 320 |
| **Extractor** | FL-FIJ-RT-EXTRACTOR-GENERAL | Flujo de Proceso: Extractor General de Reportes PlanObra Fija | /extrac | N/A |
| **Gestión Integral** | FLUJO-CONSULTA-SUB-001 | Sub-Flujo: Detención, Cancelación y Truncado de Obra | pqt_consulta | N/A |
| **Gestión Integral** | FLUJO-CONSULTA-SUB-002 | Sub-Flujo: Análisis Económico y Ajuste de Montos PO/MO | pqt_consulta | N/A |
| **Gestión Integral** | FLUJO-CONSULTA-SUB-003 | Sub-Flujo: Inspección y Gestión de Evidencias Fotográficas AWS S3 | pqt_consulta | N/A |
| **Gestión Integral** | FLUJO-CONSULTA-SUB-004 | Sub-Flujo: Trazabilidad de Movimientos de Estado y Log de Orden de Compra SAP | pqt_consulta | N/A |
| **Gestión Integral** | FLUJO-CONSULTA-SUB-005 | Sub-Flujo: Registro y Control de Parada de Reloj (Suspensión SLA) | pqt_paradaReloj | N/A |
| **Gestión Integral** | FLUJO-CONSULTA-SUB-006 | Sub-Flujo: Replicación y Creación de Clones de Itemplan | openModalClones | 10 |
| **Gestión Integral** | FLUJO-CONSULTA-SUB-007 | Sub-Flujo: Gestión de Estudios de Impacto Ambiental (EIA) y Licencias | pqt_consulta | N/A |
| **Gestión Integral** | FLUJO-CONSULTA-SUB-008 | Sub-Flujo: Emisión de Salvo Conducto y Excepción de Reembolso | pqt_consulta | N/A |
| **Gestión Integral** | FL-FIJ-RT-CONSULTA-OBRAS | Flujo Maestro de Consulta de Obras e Itemplan | pqt_consulta | N/A |
| **Gestión Integral** | FLUJO-GI-ANALISIS-ECO | Flujo Oficial de Análisis Económico | /#! | N/A |
| **Gestión Integral** | FLUJO-GI-BANDEJA-CAMBIO-PO | Flujo Oficial de Bandeja de Cambio PO y Generación PO Complejidad Diseño | getBandejaCambioPo | 186 |
| **Gestión Integral** | FL-FIJ-RT-GETBANDEJASIOM | Flujo Oficial de Bandeja SIOM | getBandejaSiom | 145 |
| **Gestión Integral** | FL-FIJ-RT-PREAPROBDI | Flujo Oficial de Bandeja Pre-Aprobación Diseño | preAprobdi | 48 |
| **Gestión Integral** | FL-FIJ-RT-BANVALSIOM | Flujo Oficial de Bandeja de Validados SIOM | banValSiom | 213 |
| **Gestión Integral** | FL-FIJ-RT-PAQUETIZADO | Flujo Oficial de Bienvenido (Landing Page Paquetizado) | paquetizado | 197 |
| **Gestión Integral** | FLUJO-GI-CAMBIO-PO-DISENO | Flujo Oficial de Cambio PO Diseño | getBandejaCambioPo | 186 |
| **Gestión Integral** | FL-FIJ-RT-LIQUIDISE | Flujo Oficial de Liquidación Administrativa (liquidise) | liquidise | 84 |
| **Gestión Integral** | FL-FIJ-RT-GETPRUEBAGOOGLEMAPS | Flujo Oficial de Prueba de Cotización de Pre-Diseño | getPruebaGoogleMaps | 301 |
| **Gestión Integral** | FLUJO-GI-REEMBOLSO-LIC | Flujo de Proceso: Bandeja de Reembolso de Licencia | getBandejaReembolsoLicencia | 400 |
| **Gestión Integral** | FLUJO-GI-REG-MASIVO-INTEGRAL | Flujo Oficial de Registro Masivo Integral | getRegCvIntegralMasivo | N/A |
| **Gestión Integral** | FL-FIJ-RT-REGULARIZAREVIDENCIAITEMPLAN | Flujo Oficial de Regularización Evidencia | /regularizarEvidenciaItemplan | 403 |
| **Gestión Integral** | FLUJO-GI-REVERSION-LIC | Flujo de Proceso: Reversion de Licencia de Itemplan | pqt_reversionLic | N/A |
| **Gestión Integral** | FL-FIJ-RT-PQT_REVERSIONTRUNCO | Flujo Oficial de Reversión Trunco En Obra a Diseño/Licencia | pqt_reversionTrunco | N/A |
| **Gestión Integral** | FLUJO-GI-VAL-REEMBOLSOS | Flujo Oficial de Validación Reembolsos | getBandejaReembolsoLicencia | N/A |
| **Gestión Integral** | FLUJO-GESTIONOBRA-SUB-001 | Sub-Flujo: Estación Pre-Diseño de Obra | obtFormularioPreDiseno | N/A |
| **Gestión Integral** | FLUJO-GESTIONOBRA-SUB-002 | Sub-Flujo: Estación Diseño Oficial de Obra | obtFormularioDiseno | N/A |
| **Gestión Integral** | FLUJO-GESTIONOBRA-SUB-003 | Sub-Flujo: Estación En Licencia de Obra | obtFormularioEnLicencia | N/A |
| **Gestión Integral** | FLUJO-GESTIONOBRA-SUB-004 | Sub-Flujo: Estación En Aprobación de Obra | obtFormularioEnAprobacion | N/A |
| **Gestión Integral** | FLUJO-GESTIONOBRA-SUB-005 | Sub-Flujo: Estación En Obra y Sincronización SIOM | obtFormularioEnObra | N/A |
| **Gestión Integral** | FLUJO-GESTIONOBRA-SUB-006 | Sub-Flujo: Estación Pre-Liquidado de Obra | obtFormularioPreLiquidado | N/A |
| **Gestión Integral** | FLUJO-GESTIONOBRA-SUB-007 | Sub-Flujo: Estación En Validación / En Verificación de Obra | obtFormularioEnValidacion | N/A |
| **Gestión Integral** | FLUJO-GESTIONOBRA-SUB-008 | Sub-Flujo: Estación Terminado de Obra | obtFormularioTerminado | N/A |
| **Gestión Integral** | FLUJO-GESTIONOBRA-SUB-009 | Sub-Flujo: Estación En Certificación de Obra | obtFormularioEnCertificacion | N/A |
| **Gestión Integral** | FLUJO-GESTIONOBRA-SUB-010 | Sub-Flujo: Estación Certificado de Obra | obtFormularioCertificado | N/A |
| **Gestión Integral** | FL-FIJ-RT-GESTION-OBRA | Flujo Maestro de Gestión de Obra e Itemplan | pqt_gestionarObra | N/A |
| **Gestión Integral** | FLUJO-FIJ-REGISTRO-INDIVIDUAL-ITEMPLAN | Flujo Oficial de Registro Individual de Itemplan (Red Fija) | N/A | N/A |
| **Gestión Integral** | FLUJO-FIJ-REGISTRO-ITEMPLAN-OIM | Flujo Oficial de Registro Individual de Itemplan O&M (OIM) y No Zonal | N/A | N/A |
| **Gestion VR** | FLUJO-VR-APROB | Flujo Oficial de Bandeja de Aprobación PO / Liquidación | liqui | 11 |
| **Gestion VR** | FLUJO-VR-APROB-OPEX | Flujo Oficial de Bandeja de Aprobación PO OPEX | liquiOpex | 296 |
| **Gestion VR** | FLUJO-VR-ATENCION | Flujo Oficial de Bandeja de Atención de Solicitudes VR | getBandejaAtencionSolicitud | 129 |
| **Gestion VR** | FLUJO-VR-PRE-APROB | Flujo Oficial de Bandeja de Pre-Aprobación PO | preAprob | 12 |
| **Gestion VR** | FLUJO-VR-SOLICITUD | Flujo Oficial de Solicitud de Gestión VR (Vales de Reserva) | getSolicitudVR | 125 |
| **Gestion VR** | FLUJO-FIJ-SOLICITUD-VR | Flujo Oficial de Solicitud, Generación y Regularización de Vales de Reserva (VR) de Materiales | N/A | N/A |
| **Obras Publicas** | FLUJO-FIJ-OBS-MADRE | Flujo Oficial de Bandeja de Observación de Itemplan Madre (Obras Públicas) | banIMadreObs | 300 |
| **Obras Publicas** | FLUJO-FIJ-REG-MADRE | Flujo Oficial de Bandeja de Registro de Itemplan Madre (Obras Públicas) | banIMadre | 285 |
| **Obras Publicas** | FLUJO-FIJ-HAB-MADRE | Flujo Oficial de Bandeja de Solicitud de Habilitación Presupuestal (IP Madre) | banSolHabPre | 406 |
| **Obras Publicas** | FLUJO-FIJ-VAL-MADRE | Flujo Oficial de Bandeja de Validación de Itemplan Madre (Obras Públicas) | banIMadreVali | 299 |
| **Obras Publicas** | FLUJO-FIJ-CON-MADRE | Flujo Oficial de Consulta de Itemplan Madre (Obras Públicas) | banIMadreCon | 292 |
| **Obras Publicas** | FLUJO-FIJ-OBRA-PUBLICA | Flujo Oficial de Gestión de Obras de Obra Pública | N/A | N/A |
| **Obras Publicas** | FLUJO-FIJ-REG-OP-MADRE | Flujo Oficial de Registro Itemplan OP (Obras Públicas) | getRegItemOp | 284 |
| **Reportes** | FL-FIJ-REP-001 | Flujo Oficial de Reporte Certificación Promotor | reporte-certificacion_promotor.md | N/A |
| **Reportes** | FL-FIJ-REP-002 | Flujo Oficial de Reporte Estatus Obras Publicas | reporte-estatus_obras_publicas.md | N/A |
| **Reportes** | FL-FIJ-REP-003 | Flujo Oficial de Reporte Evaluacion Contratas | reporte-evaluacion_contratas.md | N/A |
| **Reportes** | FL-FIJ-REP-004 | Flujo Oficial de Reporte Materiales EECC Mensual | reporte-materiales_eecc_mensual.md | N/A |
| **Reportes** | FL-FIJ-REP-005 | Flujo Oficial de Reporte Materiales SAP PO EECC | reporte-materiales_sap_po_eecc.md | N/A |
| **Reportes** | FL-FIJ-REP-006 | Flujo Oficial de Reporte Materiales SAP PO TDP | reporte-materiales_sap_po_tdp.md | N/A |
| **Reportes** | FL-FIJ-REP-007 | Flujo Oficial de Reporte Seguimiento Certificación SLA | reporte-seguimiento_certificacion_sla.md | N/A |
| **Reportes** | FL-FIJ-REP-008 | Flujo Oficial de Reporte Trunco Promotor | reporte-trunco_promotor.md | N/A |
| **Reportes** | FL-FIJ-REP-009 | Flujo Oficial de Reporte Validacion Promotor | reporte-validacion_promotor.md | N/A |
| **Reportes** | FL-FIJ-REP-010 | Flujo Oficial de Reporte Sisego Ejecutados Panel | reporte_sisego_ejecutados_panel.md | N/A |
| **Reportes** | FL-FIJ-REP-011 | Flujo Oficial de Reportes Extractor | reportes-extractor.md | N/A |
| **Reportes** | FL-FIJ-REP-012 | Flujo Oficial de Reportes Extractor Offline | reportes-extractor_offline.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-001 | Flujo Oficial de Crear CSV Detalle PO Material | crear_csv_det_po_material.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-002 | Flujo Oficial de Crear CSV Detalle Plan CIO | crear_csv_detalle_plan_cio.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-003 | Flujo Oficial de Crear CSV Sisego Paralizados | crear_csv_sisego_paralizados.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-004 | Flujo Oficial de Dashboard Situación Cloud - Exportación CSV Excel | dashboard_situacion_cloud-exportacion_csv_excel.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-005 | Flujo Oficial de Dashboard Situación Cloud - Obras con Quiebre Fija | dashboard_situacion_cloud-obras_con_quiebre_fija.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-006 | Flujo Oficial de Dashboard Situación Cloud - Obras con Quiebre Movil | dashboard_situacion_cloud-obras_con_quiebre_movil.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-007 | Flujo Oficial de Dashboard Situación Cloud - Sincronización Snapshot | dashboard_situacion_cloud-sincronizacion_snapshot.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-008 | Flujo Oficial de Dashboard Situación Cloud - Situación Obras Fija | dashboard_situacion_cloud-situacion_obras_fija.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-009 | Flujo Oficial de Dashboard Situación Cloud - Situación Obras Movil | dashboard_situacion_cloud-situacion_obras_movil.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-010 | Flujo Oficial de Dashboard Situación Cloud | dashboard_situacion_cloud.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-011 | Flujo Oficial de Detalle Plan CSV | detalleplan_csv.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-012 | Flujo Oficial de Generación OC Online | gen_oc_online.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-013 | Flujo Oficial de Generación OC Opex Online | gen_oc_opex_online.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-014 | Flujo Oficial de Generación OC Opex Robot Online | gen_oc_opex_robot_online.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-015 | Flujo Oficial de Generación Cotización Días | generar_cotizacion_dias.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-016 | Flujo Oficial de Generación Excel Comparativa Sisego Nodo | generar_excel_comparativa_sisego_nodo.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-017 | Flujo Oficial de Generación Excel Cotización | generar_excel_cotizacion.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-018 | Flujo Oficial de Generación Excel Crecimiento Vertical | generar_excel_crecimiento_vertical.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-019 | Flujo Oficial de Generación Excel CV Kit | generar_excel_cv_kit.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-020 | Flujo Oficial de Generación Excel CV SIOM | generar_excel_cv_siom.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-021 | Flujo Oficial de Generación Excel CV Sisego | generar_excel_cv_sisego.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-022 | Flujo Oficial de Generación Excel Detalle Lic | generar_excel_detalle_lic.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-023 | Flujo Oficial de Generación Excel Itemplan Madre Certi | generar_excel_item_madre_certi.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-024 | Flujo Oficial de Generación Excel Itemplan Madre Resumen | generar_excel_item_madre_resumen.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-025 | Flujo Oficial de Generación Excel Lic | generar_excel_lic.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-026 | Flujo Oficial de Generación Excel Lic EIA | generar_excel_lic_eia.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-027 | Flujo Oficial de Generación Excel Lic Finalización | generar_excel_lic_finalizacion.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-028 | Flujo Oficial de Generación Excel OT | generar_excel_ot.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-029 | Flujo Oficial de Generación Excel PO Diseño | generar_excel_po_diseno.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-030 | Flujo Oficial de Generación Excel Usuario Firma | generar_excel_usuario_firma.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-031 | Flujo Oficial de Generación Log Edit Costos Obra | generar_log_edit_costos_obra.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-032 | Flujo Oficial de Generación Vale Reserva Dev | generar_vale_reserva_dev.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-033 | Flujo Oficial de Generación VR Mat | generar_vr_mat.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-034 | Flujo Oficial de Get CV Report Edi | get_cv_report_edi.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-035 | Flujo Oficial de Get Excel Avance CV | get_excel_avance_cv.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-036 | Flujo Oficial de Get Excel Certi CV | get_excel_certi_cv.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-037 | Flujo Oficial de Get Excel Itemplan Madre CV | get_excel_itemplan_madre_cv.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-038 | Flujo Oficial de Get Excel PO Validados CV | get_excel_po_validados_cv.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-039 | Flujo Oficial de Get PO Detalle PIN Online | get_po_detalle_pin_online.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-040 | Flujo Oficial de Get Reporte 1 Liqui Cert | get_reporte1_liqui_cert.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-041 | Flujo Oficial de Get Reporte 2 PDT Val PQT Cert | get_reporte2_pdt_val_pqt_cert.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-042 | Flujo Oficial de Get Reporte OC Capex RPA | get_reporte_oc_capex_rpa.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-043 | Flujo Oficial de Get Reporte OC Opex RPA | get_reporte_oc_opex_rpa.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-044 | Flujo Oficial de Planobra CSV | planobra_csv.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-045 | Flujo Oficial de Planobra Mat CSV | planobra_mat_csv.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-046 | Flujo Oficial de Planobra MO CSV | planobra_mo_csv.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-047 | Flujo Oficial de Reporte Lic CSV | reporte_lic_csv.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-048 | Flujo Oficial de Reporte Log Users | reporte_log_users.md | N/A |
| **Reportes/Extractor** | FL-FIJ-REP-EXT-049 | Flujo Oficial de VR con Estados CSV | vr_con_estados_csv.md | N/A |
| **Transferencias** | FL-FIJ-TRANS-001 | Flujo Oficial de Integración Sirope WS | flujo_integracion_sirope_ws.md | N/A |
| **Transferencias** | FL-FIJ-TRANS-002 | Flujo Oficial de Actualización Reportes Offline | transferencia-actualizar_reportes_offline.md | N/A |
| **Transferencias** | FL-FIJ-TRANS-003 | Flujo Oficial de Carga Archivo SAP OC | transferencia-carga_archivo_sap_oc.md | N/A |
| **Transferencias** | FL-FIJ-TRANS-004 | Flujo Oficial de Carga Trazabilidad RPA OC | transferencia-carga_trazabilidad_rpa_oc.md | N/A |
| **Transferencias** | FL-FIJ-TRANS-005 | Flujo Oficial de Cargar Archivo CMS | transferencia-cargar_archivo_cms.md | N/A |
| **Transferencias** | FL-FIJ-TRANS-006 | Flujo Oficial de Carga Masiva SJ2 | transferencias-carga_masiva_sj2.md | N/A |
| **Transferencias** | FL-FIJ-TRANS-007 | Flujo Oficial de Cargar Archivo SAP Materiales PO | transferencias-cargar_archivo_sap_materiales_po.md | N/A |
| **Transferencias** | FL-FIJ-TRANS-008 | Flujo Oficial de Ingesta TXT SJ1 | transferencias-ingesta_txt_sj1.md | N/A |
| **Transferencias** | FL-FIJ-TRANS-009 | Flujo Oficial de Motor Presupuesto UPPFV2 | transferencias-motor_presupuesto_uppfv2.md | N/A |
| **Transferencias** | FL-FIJ-TRANS-010 | Flujo Oficial de Reparalizacion Presupuesto | transferencias-reparalizacion_presupuesto.md | N/A |
| **Transferencias** | FL-FIJ-TRANS-011 | Flujo Oficial de Transferencia SIOM | transferencias-transferencia_siom.md | N/A |
| **Transferencias** | FL-FIJ-TRANS-012 | Flujo Oficial de Transferencias SAP V2 | transferencias-transferencias_sap_v2.md | N/A |
