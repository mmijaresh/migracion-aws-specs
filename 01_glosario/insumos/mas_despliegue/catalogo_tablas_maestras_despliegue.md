# Catálogo de Tablas Maestras y Constantes de Negocio (Más Despliegue)

> **Propósito:** Fuente de verdad canónica (SSOT) de identificadores, estados, perfiles, permisos y catálogos de base de datos para desambiguar constantes codificadas en el backend.

---

## 1. Estados de Solicitud de Orden de Compra (`solicitud_orden_compra.estado`)

| ID (`estado`) | Descripción | Significado en Negocio |
|---|---|---|
| `1` | **PENDIENTE** | Solicitud emitida en espera de atención |
| `2` | **ATENDIDO** | Atendida con OC emitida en SAP |
| `3` | **CANCELADO** | Cancelada o descartada |
| `4` | **EN ESPERA DE EDICION** | En espera de gestión |
| `5` | **EN ESPERA DE ACTA** | En espera de gestión |

---

## 2. Promotores (`promotor.id_promotor`)

| ID (`id_promotor`) | Nombre Promotor | Estado |
|---|---|---|
| `1` | **TECNOLOGÍA** | Activo (1) |
| `2` | **B2B** | Activo (1) |
| `3` | **MAYORISTA** | Activo (1) |
| `4` | **CONCESION** | Activo (1) |
| `5` | **HFC** | Activo (1) |
| `7` | **PLANIFICACION** | Activo (1) |
| `8` | **TRANSPORTE** | Activo (1) |
| `9` | **FITEL** | Activo (1) |
| `10` | **ADMINISTRACION** | Activo (1) |

---

## 3. Gerencias (`gerencia.idGerencia`)

| ID (`idGerencia`) | Descripción Gerencia | Requiere Firma |
|---|---|---|
| `1` | **MANTENIMIENTO** | No |
| `2` | **GERENCIA DE DESPLIEGUE, MODERNIZACIÓN Y REPLIEGUES DE REDES** | Sí |
| `3` | **GERENCIA GESTION DE PROVEEDORES** | Sí |
| `4` | **GERENCIA GESTION DE REDES** | Sí |
| `5` | **GERENCIA OPERACIONES Y MANTENIMIENTO PEX** | Sí |
| `6` | **GERENCIA DE TI** | Sí |
| `7` | **GERENCIA DE PLANIFICACION Y CALIDAD DE REDES** | Sí |
| `8` | **GERENCIA DE PLANIFICACIÓN ESTRATÉGICA Y ECONÓMICA DE TECNOLOGÍA** | Sí |
| `9` | **GERENCIA DE GESTION DE REDES Y NOC** | Sí |
| `10` | **GERENCIA OPERACIÓN Y MANTENIMIENTO DE RED** | Sí |

---

## 4. Estados de Plan Obra (`estadoplan.idEstadoPlan`)

| ID (`idEstadoPlan`) | Estado | Tipo | Orden de Aprobación |
|---|---|---|---|
| `1` | **Registrado** | General | - |
| `2` | **Diseño** | General | 4 |
| `3` | **En Obra** | General | 6 |
| `4` | **Terminado** | General | 9 |
| `5` | **Cerrado** | General | - |
| `6` | **Cancelado** | General | - |
| `7` | **Diseño Ejecutado** | General | 7 |
| `8` | **Pre Registro** | General | - |
| `9` | **Pre Liquidado** | General | 5 |
| `10` | **Trunco** | General | - |
| `11` | **Diseño Parcial** | General | 8 |
| `12` | **Registrado** | 1 | - |
| `13` | **Asignado** | 1 | - |
| `14` | **Replanteado** | 1 | - |
| `15` | **Con Expediente** | 1 | - |
| `16` | **Expediente entregado** | 1 | - |
| `17` | **PEX Ejecutado** | 1 | - |
| `18` | **Suspendido** | General | - |
| `19` | **En Licencia** | General | 10 |
| `20` | **En Aprobación** | General | 1 |
| `21` | **En Verificación** | General | 2 |
| `22` | **En Certificación** | General | 3 |
| `23` | **Certificado** | General | - |
| `24` | **Pdt. OC** | General | - |
| `25` | **Pdt. Edición** | General | - |

---

## 5. Perfiles de Usuario (`perfil.id_perfil`)

| ID (`id_perfil`) | Descripción Perfil | Flg Despliegue | Estado |
|---|---|---|---|
| `3` | **TELEFONICA** | 0 | Activo |
| `4` | **ADMINISTRADOR** | 1 | Activo |
| `5` | **EECC** | 0 | Activo |
| `8` | **APROBADORES** | 0 | Activo |
| `9` | **DISENO** | 0 | Activo |
| `10` | **GESTOR VIP** | 0 | Activo |
| `11` | **INSPECCION** | 0 | Activo |
| `12` | **CUADRILLA** | 0 | Activo |
| `13` | **EECC PIN** | 0 | Activo |
| `16` | **TELEFONICA DUO** | 0 | Activo |
| `17` | **EECC DUO** | 0 | Activo |
| `19` | **EECC DISENO** | 0 | Activo |
| `20` | **CUENTAS** | 0 | Activo |
| `21` | **CONSULTOR** | 0 | Activo |
| `22` | **EECC BUSCADOR** | 0 | Activo |
| `26` | **INSPECTOR TDP** | 0 | Activo |
| `27` | **PRESUPUESTO** | 0 | Activo |
| `28` | **CERTIFICACION** | 0 | Activo |
| `29` | **LOGISTICA** | 0 | Activo |
| `30` | **OPERACION VIP** | 0 | Activo |
| `32` | **CONSULTOR CV** | 0 | Activo |
| `33` | **VALIDADOR TDP** | 0 | Activo |
| `34` | **GESTOR SISEGO** | 0 | Activo |
| `35` | **CONSULTOR COTIZACIONES** | 0 | Activo |
| `36` | **JEFE DE CUADRILLA** | 0 | Activo |
| `37` | **TECNICO** | 0 | Activo |
| `38` | **GESTOR VALIDADOR** | 0 | Activo |
| `39` | **DESPACHADOR** | 0 | Activo |
| `40` | **TRACKING** | 0 | Activo |
| `41` | **GESTOR** | 0 | Activo |
| `42` | **DESPACHADOR** | 0 | Activo |
| `43` | **ROBOT SAP** | 0 | Activo |
| `44` | **SIOM** | 0 | Activo |
| `45` | **CAP** | 0 | Activo |
| `46` | **ADMIN HFC** | 0 | Activo |
| `47` | **ACELERA** | 0 | Activo |
| `48` | **EECC MANTENIMIENTO** | 0 | Activo |
| `49` | **HUBLEAN MANTENIMIENTO** | 0 | Activo |
| `50` | **OC MANTENIMIENTO** | 0 | Activo |
| `51` | **VALIDADOR PQT** | 0 | Activo |
| `52` | **ADM CAP** | 0 | Activo |
| `53` | **GESTOR PRESUPUESTAL** | 1 | Activo |
| `56` | **GESTOR EECC MOVIL** | 1 | Activo |
| `57` | **GESTOR MOVIL TELEFONICA** | 1 | Activo |
| `58` | **EECC CONSULTAS** | 1 | Activo |
| `59` | **GESTOR B2B** | 0 | Inactivo |
| `60` | **INSPECCION2** | 0 | Inactivo |
| `61` | **GESTOR EECC PEXT** | 0 | Activo |
| `62` | **GESTOR LICENCIA** | 0 | Activo |
| `63` | **GESTOR EECC PIN** | 0 | Activo |
| `64` | **GESTOR DE PAGOS** | 0 | Activo |
| `65` | **COTIZADOR RED** | 0 | Activo |
| `66` | **JEFE DE OBRA EECC** | 0 | Activo |
| `67` | **GESTOR DE OBRA** | 0 | Activo |
| `68` | **OWNER** | 0 | Activo |
| `69` | **JEFE DE OBRA TDP** | 0 | Activo |
| `70` | **GERENTE DE OBRA** | 0 | Activo |
| `71` | **VALIDADOR DE OBRA** | 0 | Activo |
| `72` | **GESTOR GETEC** | 0 | Activo |
| `73` | **GESTOR GETEC PLANI** | 0 | Activo |
| `74` | **CONSULTOR NEW** | 0 | Activo |
| `75` | **GESTOR OO.PP** | 0 | Activo |
| `76` | **SOPORTE** | 0 | Activo |
| `77` | **GESTOR DE QUIEBRES** | 0 | Activo |
| `78` | **PLANESTRATEGICA_RPA** | 0 | Activo |
| `79` | **DESPLIEGUE_APAGADOS_GESTOR** | 0 | Activo |
| `80` | **DESPLIEGUE_ENERGIA_GESTOR** | 0 | Activo |
| `81` | **DESPLIEGUE_SOPORTE** | 0 | Activo |
| `82` | **DESPLIEGUE_ENERGIA_CONTRATAS** | 0 | Activo |
| `83` | **DESPLIEGUE_MOVIL_GESTOR** | 0 | Activo |
| `84` | **DESPLIEGUE_MOVIL_CONTRATAS** | 0 | Activo |
| `85` | **DESPLIEGUE_REDES_GESTOR** | 0 | Activo |
| `86` | **IMPLANTACION_SISEGOS_GESTOR** | 0 | Activo |
| `87` | **PLANESTRATEGICA_CONTROLADOR** | 0 | Activo |
| `88` | **MAYORISTA_GESTOR** | 0 | Activo |
| `89` | **OYM_CENTROLIMA_GESTOR** | 0 | Activo |
| `90` | **OYM_NORORIENTE_GESTOR** | 0 | Activo |
| `91` | **PLANACCESOS_MOVIL_GESTOR** | 0 | Activo |
| `92` | **DESPLIEGUE_APAGADOS_JEFE** | 0 | Activo |
| `93` | **DESPLIEGUE_ENERGIA_JEFE** | 0 | Activo |
| `94` | **DESPLIEGUE_REDES_JEFE** | 0 | Activo |
| `95` | **DESPLIEGUE_GERENTE** | 0 | Activo |
| `96` | **OYM_JEFE** | 0 | Activo |
| `97` | **OYM_GERENTE** | 0 | Activo |
| `98` | **PLANACCESOS_GERENTE** | 0 | Activo |
| `99` | **TERRITORIO_PEX_GESTOR** | 0 | Activo |
| `100` | **TERRITORIO_PEX_JEFE** | 0 | Activo |
| `101` | **TERRITORIO_INGENIERIA_SOPORTE** | 0 | Activo |
| `102` | **TERRITORIO_INGENIERIA_CONTRATAS** | 0 | Activo |
| `103` | **TERRITORIO_GERENTE** | 0 | Activo |
| `104` | **TERRITORIO_INGENIERIA_VERTICAL_GESTOR** | 0 | Activo |
| `105` | **TERRITORIO_INGENIERIA_PUBLICAS_GESTOR** | 0 | Activo |
| `106` | **TERRITORIO_INGENIERIA_SISEGOS_GESTOR** | 0 | Activo |
| `107` | **TERRITORIO_INGENIERIA_JEFE** | 0 | Activo |
| `108` | **DESPLIEGUE_MOVIL_JEFE** | 0 | Activo |
| `109` | **PLANACCESOS_HOMOLOGACION_GESTOR** | 0 | Activo |
| `110` | **PLANACCESOS_FIJO_GESTOR** | 0 | Activo |
| `111` | **DESPLIEGUE_REDES_CONTRATAS** | 0 | Activo |
| `112` | **MAYORISTA_JEFE** | 0 | Activo |
| `113` | **MAYORISTA_GERENTE** | 0 | Activo |
| `114` | **DESPLIEGUE_ENERGIA_CONTRATAS_JEFE** | 0 | Activo |
| `115` | **DESPLIEGUE_MOVIL_CONTRATAS_JEFE** | 0 | Activo |
| `116` | **DESPLIEGUE_REDES_CONTRATAS_JEFE** | 0 | Activo |
| `117` | **PLANACCESOS_JEFE** | 0 | Activo |
| `118` | **TERRITORIO_INGENIERIA_CONTRATAS_JEFE** | 0 | Activo |
| `119` | **TERRITORIO_INGENIERIA_PIN_GESTOR** | 0 | Activo |
| `120` | **TERRITORIO_INGENIERIA_GESTOR** | 0 | Activo |
| `121` | **PLANACCESOS_TRANSPORTE_GESTOR** | 0 | Activo |
| `122` | **AUDITORIA_CONSULTOR** | 0 | Activo |
| `123` | **TERRITORIO_PEX_SUPERVISOR** | 0 | Activo |
| `124` | **TI_SOPORTE** | 0 | Activo |
| `125` | **TERRITORIO_PEX_CERTIFICADOR** | 0 | Activo |
| `126` | **TERRITORIO_PEX_HFC_OPERACIONES** | 0 | Activo |
| `127` | **OYM_SUPERVISOR** | 0 | Activo |
| `128` | **REDES_GESTOR** | 0 | Activo |
| `129` | **CALIDAD_BUCLE_GESTOR** | 0 | Activo |
| `130` | **CALIDAD_SBEFLM_GESTOR** | 0 | Activo |
| `131` | **CALIDAD_BUCLE_GESTOR_APROBADOR** | 0 | Activo |
| `132` | **CALIDAD_SBEFLM_GESTOR_APROBADOR** | 0 | Activo |
| `133` | **CALIDAD_JEFE** | 0 | Activo |
| `134` | **CALIDAD_GERENTE** | 0 | Activo |
| `135` | **DESPLIEGUE_MOVIL_CONTRATAS_REGEVI** | 0 | Activo |
| `136` | **SEGOPE_SOD_ANALISTA** | 0 | Activo |

---

## 6. Catálogo de Permisos y Rutas del Sistema (`permisos`)

| ID (`id_permiso`) | Descripción Permiso | Ruta Legacy (`route`) | Padre (`id_padre`) |
|---|---|---|---|
| `10` | Gestión Obra | `` |  |
| `11` | Bandeja Aprob | `liqui` | 229 |
| `12` | Bandeja Pre Aprob | `preAprob` | 229 |
| `13` | Consulta | `consulta` | 10 |
| `14` | Reportes | `` |  |
| `16` | Aprobaci&oacute;n | `` |  |
| `19` | Transferencias | `` |  |
| `21` | Web Unificada | `tranwu` | 19 |
| `22` | Carga Masiva Plan de Obra | `pocar` | 232 |
| `24` | Mantenimiento | `` |  |
| `25` | Subproyecto, Pep, Grafo | `mspg` | 319 |
| `26` | Bandeja de Expediente | `expediente` | 10 |
| `27` | Carga Masiva Detalle Plan | `dpcarga` | 10 |
| `28` | Extractor | `extrac` | 54 |
| `29` | Detalle de Obra | `detalleObra` | 10 |
| `30` | Registro individual | `regindpo` | 10 |
| `32` | Transferencias SAP | `sapfi` | 231 |
| `33` | Bandeja Pre - Certifica | `preAproMo` | 16 |
| `34` | Usuarios | `mUsuario` | 241 |
| `35` | Seguimiento EECC | `segec` | 14 |
| `36` | Consulta Bandeja Pre - Certifica | `conPreCerti` | 16 |
| `37` | Cuadro de Mando | `segpdo2` | 14 |
| `38` | Liquidaci&oacute;n PO | `` |  |
| `39` | Seguimiento PO | `segpdo3` | 14 |
| `41` | Carga Masiva Fechas PO | `updatefech` | 232 |
| `42` | Gestionar PO | `gestpo` | 10 |
| `43` | Proyecto - Sub Proyecto | `mproyecto` | 24 |
| `46` | Seguimiento Avance Operativa | `segava` | 14 |
| `48` | Bandeja Validacion Diseño | `preAprobdi` | 237 |
| `50` | Dise&ntilde;o | `` |  |
| `51` | Area & Estaci&oacute;n | `EstacionArea` | 241 |
| `54` | Proceso + Despliegues | `` |  |
| `55` | Librer&iacute;a Registro PTR | `plantaInterna` | 245 |
| `56` | Librer&iacute;a Detalle | `detallePI` | 245 |
| `58` | Bandeja Pre - Certificaci&oacute;n II | `preAproMo2` | 250 |
| `59` | Bandeja Aprobaci&oacute;n | `aprobInterna` | 54 |
| `60` | Editar PO + Despliegues | `editPtrPI` | 245 |
| `61` | Consulta Bandeja Pre - Certifica | `preAproMoCon` | 250 |
| `62` | Perfil - Acceso | `mpermiperfil` | 241 |
| `63` | Bandeja Pdte Adjudicaci&oacute;n | `bAdju` | 50 |
| `64` | Bandeja Pdte Ejecuci&oacute;n | `bEjec` | 50 |
| `65` | Bandeja Pendiente | `bandPendientes` | 54 |
| `66` | PO PTR Primer Aprob | `iplanptrfaprob` | 14 |
| `67` | Validación Ficha Técnica | `rftec` | 68 |
| `68` | Inspecciones | `` |  |
| `69` | Registro CV | `getBandejaRegCvNegocio` | 233 |
| `70` | Aprobaci&oacute;n CV | `bacv` | 233 |
| `71` | Crecimiento Vertical | `` |  |
| `72` | Presupuesto | `` |  |
| `73` | L&iacute;nea TORO | `listar_toro` | 72 |
| `74` | Listar PEPS | `listar_pep` | 238 |
| `76` | Bandeja Gestión CV | `banEditCV` | 233 |
| `77` | Vale de Reserva | `` |  |
| `78` | Carga Correcci&oacute;n de VR | `VRupWU` | 77 |
| `79` | Carga VR | `VRLoad` | 19 |
| `80` | Seguimiento Vale de Reserva | `VRReporte` | 14 |
| `81` | Inspección CIO | `banTerFT` | 68 |
| `82` | Extractor Toro | `extractor_toro` | 72 |
| `83` | Estatus CAPEX | `reporte_toro` | 238 |
| `84` | Liquidación Administrativa | `liquidise` | 237 |
| `85` | Actualización Itemplan | `editPOlite` | 10 |
| `86` | Cuadrillas | `mCentral` | 24 |
| `87` | Mantenimiento Log | `ManLog` | 24 |
| `88` | Gesti&oacute;n de Requerimientos | `` |  |
| `90` | Bandeja Soporte | `bandejaSopReq` | 88 |
| `91` | Seguimiento Ficha T&eacute;cnica | `repFicha` | 14 |
| `92` | Registro Obra | `regindPI` | 54 |
| `93` | Ayuda Plan de Obra-SINFIX | `` |  |
| `94` | Cartillas | `helpCartilla` | 93 |
| `95` | Editar Estado PO | `ediPOEstado` | 10 |
| `96` | Bandeja Cotizaci&oacute;n | `bandejaCotizacion` | 54 |
| `97` | Reporte Pre - Certificacion CV | `preCertiCV` | 248 |
| `99` | Bandeja Validaci&oacute;n | `bandejaValidacion` | 54 |
| `100` | Estatus Presupuesto | `estatusP` | 238 |
| `101` | Bandeja Pre - Dise&ntilde;o | `bandejaPreDiseno` | 50 |
| `102` | Reporte Certificaci&oacute;n CV | `repoCerti` | 248 |
| `103` | Bandeja PO Rechazadas | `bandejaRechazados` | 54 |
| `104` | Pep - Grafo - Lite | `mspglite` | 24 |
| `105` | Reporte Certificaci&oacute;n | `bandejaCertificacion` | 247 |
| `107` | Estatus VR CV | `reporteVR` | 233 |
| `108` | Bandeja Certificaci&oacute;n MO | `banCerMO` | 109 |
| `109` | Certificaci&oacute;n | `` |  |
| `110` | Bandeja de Alarmas | `banAlarm` | 250 |
| `111` | Partidas - + Despliegues | `regActSubPI` | 244 |
| `112` | VR-CV Integral | `regVREECC` | 253 |
| `113` | Cotizaci&oacute;n | `` |  |
| `114` | Registro de Cotizacion RED | `reCoti` | 230 |
| `115` | Validar Cotizacion RED | `valCoti` | 230 |
| `116` | Gesti&oacute;n ERC | `` |  |
| `117` | Bolsa Presupuesto | `bolsaPresupuesto` | 116 |
| `118` | Aprobaci&oacute;n de Retiro | `apruebaSoliRetiro` | 116 |
| `119` | Solicitud de Retiro | `solicitudRetiro` | 116 |
| `120` | File PO | `extractorInterno` | 24 |
| `121` | Liquidaci&oacute;n de Retiro | `liquiRetiro` | 116 |
| `122` | Validaci&oacute;n de Retiro | `validacionRetiro` | 116 |
| `124` | Liberar HG | `desCert` | 109 |
| `125` | Solicitud Gestión VR  | `getSolicitudVR` | 229 |
| `126` | Status Certificaci&oacute;n MO | `estaCerti` | 250 |
| `127` | Carga Orden de Compra | `uploadOc` | 109 |
| `128` | Bandeja Solicitud VR | `getBandejaSolicitudVr` | 229 |
| `129` | Bandeja Atencion Solicitud | `getBandejaAtencionSolicitud` | 229 |
| `130` | Gestion VR | `` |  |
| `131` | Reporte Detalle Pre-certificacion CV | `preCertiCVDet` | 248 |
| `132` | Solicitud de VR | `solicitudVR` | 233 |
| `133` | Transferencia Sirope | `upSirope` | 231 |
| `134` | Re-asignacion EE.CC. CV | `editSubproCV` | 233 |
| `136` | Agendamiento | `` |  |
| `137` | Bandeja Banda Horaria | `getMantenimientoBandaHoraria` | 136 |
| `138` | Matriz cuotas | `getMatrizAgendamiento` | 136 |
| `139` | Agendar | `getAgendamiento` | 136 |
| `140` | Confirmación de Agenda | `getConfirmarAgendamiento` | 136 |
| `141` | Editar SubProyecto Masivo | `editSubProyectMasivo` |  |
| `142` | Reporte Detalle Certificaci&oacute;n | `getReportePI` | 247 |
| `143` | Bandeja Alarma CV | `bandeAlarmCV` |  |
| `144` | Gestión SIOM | `` |  |
| `145` | Bandeja SIOM | `getBandejaSiom` | 237 |
| `146` | Switch Envio SIOM | `getSwitchSiom` | 236 |
| `147` | Reporte de Cert. MO | `repCertMO` | 250 |
| `148` | Registro Individual PO | `regIndiPO` |  |
| `149` | Bandeja Cancelaci&oacute;n PO | `cancelPO` | 229 |
| `150` | Generar PO Masivo | `getCargaMasivaItemplan` | 232 |
| `151` | Mantenimiento kit | `getKitPlantaExterna` | 244 |
| `152` | Mantenimiento SubProyecto - AutoAprobacion PO | `manSubProyAutoAProb` | 24 |
| `153` | Materiales | `mantMaterial` | 241 |
| `154` | Editar Fecha Inicio de Obra | `banNoFI` | 10 |
| `155` | Validacion FichaTecnica CV | `banFTCV` | 68 |
| `157` | Entidad de Licencias | `mantEntidad` | 241 |
| `158` | Estatus Certificación por Jefatura | `repCertMO2` | 250 |
| `159` | Reporte de Cert. Mo - SubPro | `repCertMO3` | 250 |
| `160` | Partidas - PEX | `mantPartidas` | 244 |
| `161` | Proyecto Estaci&oacute;n Partida | `mantProyEstPart` | 244 |
| `162` | Preciario Bucle 2019 | `getPreciario2019` | 244 |
| `163` | Registro Masivo Licencias | `mantLicMasivo` |  |
| `164` | Mantenimiento Sub Proy. Sin Diseño | `getSubProyectoSinDiseno` | 24 |
| `165` | Carga MAT/MO | `getCargaOfflinePO` | 19 |
| `166` | Creación PO Diseño Gráfico | `getPoRegistroGrafico` | 249 |
| `167` | Sisego | `` |  |
| `168` | Bandeja Cluster Cotizacion  | `cotclus` | 167 |
| `169` | Estatus Obras Publicas | `repOPxSubproy` | 239 |
| `170` | Mantenimiento Almacen | `mantAlmacen` | 241 |
| `171` | Transferecia SIOM | `getTransferenciaSiom` | 19 |
| `172` | Bandeja Editar CV Negocio II | `banEditCV2` | 233 |
| `173` | Cuadro Mando Despliegue CV | `reporteCV
` | 233 |
| `174` | Mantenimiento Placas | `mantPlacas` | 24 |
| `175` | Bandeja Resumen PO | `getBandejaResumenPo` | 109 |
| `176` | Mantenimiento Placas con VR | `mantPlacaxVR` | 24 |
| `177` | Editar Vale Reserva PO | `editVRPO` | 228 |
| `178` | Bandeja Firma Digital  | `getBandejaFirmaDigitalMO` | 109 |
| `179` | Mantenimiento Jefatura | `mantJefatura` | 241 |
| `180` | Creación PO Cotización | `getPoRegistroCotizacion` | 249 |
| `182` | Bandeja Cotización Sisegos | `getBandejaCotizacionIndividual` | 230 |
| `183` | Bandeja CV Diseño | `getBandejaDisenoCv` | 233 |
| `184` | Transferencia Sam | `getTransferenciaSam` | 19 |
| `185` | Consultar Cotización Sisegos | `getConsultaCotizacionInd` | 230 |
| `186` | Cambio PO Diseño | `getBandejaCambioPo` | 237 |
| `187` | Bandeja Validación Cotización Sisegos | `getBandejaValidCotizacion` | 230 |
| `188` | Resumen SIOM - Tenico 1 | `repSiomTecFll` | 144 |
| `189` | Resumen SIOM - Tenico 2 | `repSiomTec` | 144 |
| `190` | Tableros de Comando | `` |  |
| `191` | Reporte Bandeja Aprobacion 1 | `repBaXHoras` | 190 |
| `192` | Reporte Bandeja Aprobacion 2 | `repBaXProy` | 190 |
| `193` | Bandeja Cancelacion OS | `getBanCanSiom` | 234 |
| `194` | Paquetizado | `` |  |
| `195` | Mantenimiento | `` |  |
| `196` | Plan de Obra | `` |  |
| `197` | Bienvenido | `paquetizado` | 237 |
| `198` | Proyecto - Sub Proyecto P | `pqt_mproyecto` | 241 |
| `199` | Central | `pqt_mcentral` | 241 |
| `200` | Registro Itemplan | `pqt_regindpo` | 237 |
| `201` | Consulta + Despliegues | `pqt_consulta` | 54 |
| `202` | Gestion Obra Pqt | `` |  |
| `203` | Form. Pre Diseño | `obtFormularioPreDiseno` | 246 |
| `204` | Form. Diseño | `obtFormularioDiseno` | 246 |
| `205` | Form. En Licencia | `obtFormularioEnLicencia` | 246 |
| `206` | Form. En Aprobacion | `obtFormularioEnAprobacion` | 246 |
| `207` | Form. En Obra | `obtFormularioEnObra` | 246 |
| `208` | Form. Pre Liquidado | `obtFormularioPreLiquidado` | 246 |
| `209` | Form. En Validacion | `obtFormularioEnValidacion` | 246 |
| `210` | Form. Terminado | `obtFormularioTerminado` | 246 |
| `211` | Form. En Certificacion | `obtFormularioEnCertificacion` | 246 |
| `212` | Form. Certificado | `obtFormularioCertificado` | 246 |
| `213` | Bandeja Validados SIOM | `banValSiom` | 237 |
| `216` | Solicitud Usuario SIOM | `getFormSolicitudSiom` | 234 |
| `217` | Bandeja Solicitud Usuario SIOM | `getBandejaSolicitudU` | 234 |
| `218` | Consulta Solicitud Usuario | `getConsultaSolUsuario` | 234 |
| `219` | CCD | `` |  |
| `220` | WorkFlow de Observaciones | `pqt_gestion_incidencias` | 235 |
| `221` | Gestion Tipo de Observaciones | `pqt_gestion_tipo_incidencias` | 228 |
| `222` | Gestion Modulos | `pqt_gestion_modulo` | 228 |
| `223` | Asignacion de Responsable Modulo | `pqt_asignacion_responsable_modulo` | 228 |
| `224` | Presupuesto - Proyecto | `getBoPep` | 238 |
| `225` | Mantenimiento Motivo Siom | `getMantenimientoMotivoSiom` | 241 |
| `226` | Control Solicitud Usuario | `getControlSolicitudUsuario` | 234 |
| `227` | Detalle Certificaci&oacute;n | `banPiCer` | 247 |
| `228` | Configuracion | `` |  |
| `229` | Gestion VR | `` |  |
| `230` | Cotizaci&oacute;n | `` |  |
| `231` | Transferencias | `` |  |
| `232` | Cargas | `` |  |
| `233` | C. Vertical | `` |  |
| `234` | SIOM | `` |  |
| `235` | WorkFlow | `` |  |
| `236` | SIOM | `` |  |
| `237` | Gestion Integral | `` |  |
| `238` | Presupuesto | `` |  |
| `239` | Reportes | `` |  |
| `240` | Bienvenida Extra | `` |  |
| `241` | Nuevo Modelo | `` |  |
| `242` | Gestion de Obra | `` |  |
| `243` | Gestionar Hoja Gestion | `gesHoGes` | 250 |
| `244` | Certificación | `` |  |
| `245` | Y - Librerias | `` |  |
| `246` | Z - Forms | `` |  |
| `247` | Proceso + Despliegues | `` |  |
| `248` | C. Vertical | `` |  |
| `249` | Diseño | `` |  |
| `250` | Planta Externa | `` |  |
| `251` | Alarmas | `` |  |
| `252` | Control De Tramas | `getControlTramas` | 251 |
| `253` | Crecimiento Vertical | `` |  |
| `255` | Obras Deuda B2B | `getControlPreMo` | 270 |
| `256` | Bandeja Orden Compra CAPEX | `createOC` | 308 |
| `257` | Reporte Gestion OC | `reporteSub` | 109 |
| `258` | Diagnostico Pep Sisegos | `banPepSise` | 238 |
| `259` | Obras Nuevas | `banConPre` | 270 |
| `260` | Gestion ItemFault | `` |  |
| `261` | Registro ItemFault | `regItemfault` | 260 |
| `262` | Consulta ItemFault | `consultaItemfault` | 260 |
| `263` | Cotizacion | `` |  |
| `264` | Gestion VR | `` |  |
| `265` | Bandeja Cotizacion | `consultaItemfaultCoti` | 230 |
| `266` | Bandeja de Aprobacion | `consultaPreaprobacion` | 264 |
| `267` | Actualizacion Itemplan Fase | `editPOlite2` | 10 |
| `268` | Gestion de Opex | `` |  |
| `269` | Registro de Opex | `mConfigOpex` | 268 |
| `270` | Bandejas de Exceso | `` |  |
| `271` | Consulta de Evidencias | `mConsultaZip` | 250 |
| `272` | Bandeja Orden Compra OPEX | `` |  |
| `273` | Bandeja Solicitud OC | `ItemFaultOC` | 272 |
| `274` | Gestionar Planificacion | `getPlanificacionAdmin` | 233 |
| `275` | Consulta Obras Nuevas | `consBanje` | 270 |
| `276` | Consulta Obras Deuda B2B | `banPrepMo` | 270 |
| `277` | Gestionar  Exceso | `` |  |
| `278` | Bandeja de Exceso | `mControlExceso` | 277 |
| `279` | Transferencias SAP V2 | `sapfiv2` | 231 |
| `280` | Actualizar Reportes OFF LINE | `reloadAllReport` | 231 |
| `281` | Evaluacion PEP SISEGO | `sisegoEvaluar` | 238 |
| `282` | Cuentas OPEX | `mConfigOpexItem` | 238 |
| `283` | Bandeja Orden Compra OPEX | `mCreacionOCItemplan` | 308 |
| `284` | Registro Itemplan OP | `getRegItemOp` | 298 |
| `285` | Bandeja de registro IP Madre | `banIMadre` | 298 |
| `286` | Bandeja Validacion de Obras | `baVaPoPqt` | 250 |
| `287` | Preciario 2020 | `mantPreciario` | 244 |
| `288` | Bandeja Orden Compra IP Madre | `ocItemplanMadre` | 308 |
| `289` | Listar PEPS Moviles | `mMovilesPep` | 238 |
| `290` | PEPS Moviles Proyecto | `mMovilesPepProyecto` | 238 |
| `291` | Carga Cto - Robot | `getCargaArchivoRobot` | 230 |
| `292` | Consulta Itemplan Madre | `banIMadreCon` | 298 |
| `293` | Bandeja de Espera (Obras) | `getBaEspe` | 250 |
| `294` | Bandeja de Obras Validadas Sin OC | `getBaValPqt` | 109 |
| `295` | Bandeja Espera Cotizacion | `getBandejaEspera` | 230 |
| `296` | Bandeja Aprob (OPEX) | `liquiOpex` | 229 |
| `297` | Subproyecto Estación PartidaTransporte | `mantPartSubProy` | 244 |
| `298` | O. Publicas | `` |  |
| `299` | Bandeja Validacion de IP madre | `banIMadreVali` | 298 |
| `300` | Bandeja Observacion de IP madre | `banIMadreObs` | 298 |
| `301` | Atencion Masiva de Orden Compra CAPEX | `upMasiOcMen` | 308 |
| `302` | Bandeja Descarga Actas OC | `getDescargaActasOcMasiva` | 109 |
| `303` | PEP disponibles | `mPepOrigen` | 319 |
| `304` | Modulo + Despliegues | `moduloTransporte` |  |
| `305` | Validacion / Edicion CV  | `valInte` | 248 |
| `306` | Pre-diseño digital CV | `getDescargaRobotCv` | 233 |
| `307` | Gestion Masiva de Orden Compra CAPEX | `upMasiCreOcMen` | 308 |
| `308` | Orden De Compra | `` |  |
| `309` | Modulo + Despliegues | `moduloTransporte` |  |
| `310` | Registro Itemplan + Despliegues | `regItemTransporte` | 309 |
| `311` | Cotización + Despliegues | `getCotizacionTransporte` | 309 |
| `312` | Aprobación + Despliegues | `getAprobTransporte` | 309 |
| `313` | Bandeja Solicitud OC | `getBandejaSolOcTransp` | 309 |
| `314` | Liquidación + Despliegues | `getLiquidacionOcTransp` | 54 |
| `315` | Validación + Despliegues | `getBandejaValidaTransp` | 309 |
| `316` | Certificación + Despliegues | `getCertificacionTransporte` |  |
| `317` | Bandeja Certificación | `getBandejaCertificacionTransp` | 316 |
| `318` | Cambiar EECC & Sub Proyecoto | `changeecmas` | 241 |
| `319` | Presupuesto + Despliegues | `` |  |
| `320` | Bolsa PEP | `getBoPep` | 319 |
| `321` | Transferencia + Despliegues | `` |  |
| `322` | Sap Fija | `sapfiv2` | 321 |
| `323` | Margen PEP | `getMargenPep` | 319 |
| `324` | Mant. Linea OPEX | `getLineaOpex` | 319 |
| `325` | Mant. Linea Opex X Fase | `getLineaOpexFase` | 319 |
| `326` | Mant. Combinatoria | `getLineaOpexCombinatoria` | 319 |
| `327` | Conf. Linea Opex SubProyecto | `getLineaOpexFaseSubproyecto` | 319 |
| `328` | Atencion Masiva de Orden Compra OPEX | `upMasiOcMenOpex` | 308 |
| `329` | Bandeja Quiebres Capex | `getBandejaPresuOCCapex` | 308 |
| `330` | Registro Masivo Integral CV | `getRegCvIntegralMasivo` | 237 |
| `331` | Validación Reembolsos | `getBandejaReembolsoLicenciaMovil` | 237 |
| `332` | Regularización Evidencia | `reguEviIpMasDespliegue` | 54 |
| `333` | Actualización de Sitios | `getUpdCodigoUnico` | 54 |
| `334` | Carga de Partidas SBE | `getMantenimientoSbe` | 54 |
| `335` | Consulta Margen Pep | `getConsultaMargenPep` | 54 |
| `336` | Consulta Quiebres Proveedor | `getQuiebresProveedor` | 54 |
| `337` | Bandeja Quiebres Opex | `getBandejaQuiebreOpex` | 308 |
| `338` | Mantenimiento Contrato Marco & Partidas | `getMantContrato` | 54 |
| `339` | Mantenimiento Equipo | `getManteEquipo` | 241 |
| `340` | Mant. SubProyecto x Equipo  | `getManteSubProyxEquipo` | 241 |
| `341` | Bandeja Aprobación PO Equipo | `getBandejaAprobPoEquipo` | 54 |
| `342` | Asociación Partidas SBE | `getAsocPartidaxSubProyecto` | 54 |
| `343` | Mant. Id Producto | `getMantIdProducto` | 319 |
| `344` | Mant. Linea Opex Proveedor | `getMantLineaOpexProveedor` | 319 |
| `345` | Mant. Linea Opex Proveedor | `getMantLineaOpexProveedor` | 238 |
| `444` | Ver solo datos de B2B | `` | 319 |
| `445` | Ver todos los datos excepto B2B | `` | 319 |
| `446` | Agregar nueva bolsa PEP | `` | 319 |
| `447` | Eliminar bolsa PEP | `` | 319 |
| `448` | Itemplan Grupal + Despliegues | `` |  |
| `449` | Registro IP Grupal | `ItemplanBolsa/registro` | 448 |
| `450` | Consulta IP Grupal | `ItemplanBolsa/consulta` | 448 |
| `451` | Orden De Compra IP Grupal | `` |  |
| `452` | Bandeja Orden Compra Grupal | `SolicitudOcBolsa/getBandeja` | 451 |
| `453` | Bandeja Quiebres Oc Grupal | `SolicitudOcBolsa/getBandejaQuiebre` | 451 |

---

## 7. Motivos de Quiebre y Suspensión (`motivo.idMotivo`)

| ID (`idMotivo`) | Descripción Motivo | Tipo | Origen |
|---|---|---|---|
| `1` | Causa Cliente | 2 | 0 |
| `2` | Pedido del Negocio | 2 | 0 |
| `3` | Oposición de vecinos | 2 | 0 |
| `4` | Energía | 2 | 0 |
| `5` | Local no habilitado | 2 | 0 |
| `6` | Sitio caído | 2 | 0 |
| `7` | Sin gabinete | 2 | 0 |
| `8` | Pendiente permiso | 2 | 0 |
| `9` | Contingencia | 2 | 0 |
| `10` | Insuficiencia de datos | 2 | 0 |
| `11` | SIN PRESUPUESTO_(PEP) | 1 | 0 |
| `12` | PDTE DE AGENDA | 1 | 0 |
| `13` | NO HAY CONTACTOS (YA ESTUVO AGENDADO) | 1 | 0 |
| `15` | LOCAL/AMBIENTE NO HABILITADO | 1 | 0 |
| `16` | PDTE CLIENTE | 1 | 0 |
| `17` | Cliente no dispone de bastidor en su local | 1 | 1 |
| `18` | Cliente no tiene su ambiente de equipos completamente adecuado | 1 | 1 |
| `19` | Cliente no otorga permisos para replanteo | 1 | 1 |
| `20` | Cliente no otorga permisos para ejecución de obra | 1 | 1 |
| `21` | Segmento no dispone de presupuesto | 1 | 1 |
| `22` | Caso SF errado o incompleto | 1 | 1 |
| `23` | Pendiente de aprobación de cotización adicional | 1 | 1 |
| `24` | Pendiente de confirmar dirección | 1 | 1 |
| `25` | PDTE. RED | 1 | 0 |
| `26` | PDTE. SEGMENTO | 1 | 0 |
| `27` | AGENDA EJEC | 1 | 0 |
| `28` | CANCELADO | 1 | 0 |
| `29` | LICENCIAS | 1 | 0 |
| `30` | PDTE. DISEÑO | 1 | 0 |
| `31` | Por Migración UM | 2 | 0 |
| `33` | SIN CONTACTOS Y/O SIN ACCESO LOCAL | 1 | 0 |
| `34` | LOCAL DE DIFICIL ACCESO O ZONA RURAL | 1 | 0 |
| `35` | DIRECCION O COORDENADAS ERRADAS | 1 | 0 |
| `36` | FALTA INFORMACION ENLACE PRINCIPAL | 1 | 0 |
| `37` | NO HAY CARTOGRAFIA Y/O PLANO DE INFRAESTRUCTURA | 1 | 0 |
| `38` | FALLA SISTEMA INVENTARIO Y/O SISTEMA PLAN DE OBRAS DE TELEFONICA | 1 | 0 |
| `39` | Mal Registro PO | 3 | 2 |
| `40` | Cierre de Obra | 3 | 2 |
| `41` | Por Solicitud de Telefónica | 3 | 2 |
| `42` | SIN CONFIGURACION PEP | 1 | 0 |
| `43` | No existe oportunidad | 1 | 1 |
| `44` | Error en Caso | 1 | 1 |
| `45` | No tiene caso | 1 | 1 |
| `46` | CONTINGENCIA SOCIAL | 1 | 1 |
| `47` | DERIVACION A UMG | 3 | 2 |
| `48` | Ejecución en proceso | 4 | 0 |
| `49` | Problemas de acceso | 4 | 0 |
| `50` | Actividad no iniciada | 4 | 0 |
| `51` | Sin facilidades tecnicas | 4 | 0 |
| `52` | Sin infraestructura | 4 | 0 |
| `53` | Dirección errada | 5 | 1 |
| `54` | No existe planta de FO | 5 | 1 |
| `55` | No existe capacidad de Transporte | 5 | 1 |
| `56` | No existe planta de Transporte | 5 | 1 |
| `57` | Otro | 5 | 1 |
| `58` | Planta Existente | 5 | 1 |
| `59` | No existe caja NAP | 5 | 1 |
| `60` | No hay condiciones para atencion NAP | 5 | 1 |
| `61` | Distancia Excesiva para la solicitud | 5 | 1 |
| `62` | No hay planta de Cobre | 5 | 1 |
| `63` | No hay recursos de datos | 5 | 1 |
| `64` | Información Inconsistente | 5 | 1 |
| `65` | PEP bloqueada o PEP con cierre | 1 | 0 |
| `66` | Pendiente entrega cronograma Certificación | 1 | 0 |
| `67` | SIN COTIZACION | 1 | 0 |
| `68` | Paralizado por Smart Web | 1 | 0 |
| `69` | Pedido | 1 | 0 |
| `70` | Bloqueado a pedido del negocio | 1 | 0 |
| `71` | Motivo Gics Web | 1 | 0 |
| `72` | Bloqueado a pedido del Negocio II | 1 | 0 |
| `73` | Problema en cuenta OPEX | 1 | 0 |
| `74` | Revision de Deuda con Negocio | 2 | 0 |
| `85` | Falta de presupuesto en el PEP (Capex) o llave presupuestal (Opex) | 7 | 0 |
| `86` | Error en el monto del acta de aceptación con respecto al monto de la orden de compra en SRM | 7 | 0 |
| `87` | Falta del visto bueno del Gerente | 7 | 0 |
| `88` | Fecha emisión del acta de aceptación mayor a 7 días de la fecha de ingreso a Gestión Económica | 7 | 0 |
| `89` | Falta del envío del acta de aceptación | 7 | 0 |
| `90` | Orden de compra anulada | 7 | 0 |
| `91` | Presupuesto Automático |  | 0 |
| `92` | LA DIFERENCIA DEL COSTO SAP SUPERA A 1 AL DE LA WEB PO |  | 0 |
| `93` | SUPERA EL VALOR PREVISTO PARA EL CONTRATO |  | 0 |
| `94` | Falta Presupuesto (HUBLEAN) |  | 0 |
| `95` | Sin presupuesto en el CM | 7 | 0 |
| `96` | No se encuentra el codigo de material en el SRM | 7 | 0 |
| `97` | PEP con cierre tecnico | 7 | 0 |
| `98` | ERROR SAP - PEP EN NEGATIVO | 7 | 0 |
| `99` | CONTRATO MARCO - SIN PPTO | 7 | 0 |
| `100` | CECO/CUENTA CONTABLE/AREA FUNCIONAL - SIN PPTO | 7 | 0 |
| `101` | SIN REPORTE FOTOGRAFICO | 7 | 0 |
| `102` | ERROR DE EVIDENCIA - FALTA GUIA DE REMISION | 7 | 0 |
| `103` | EVIDENCIA INCOMPLETA | 7 | 0 |
| `104` | REPORTE FOTOGRAFICO PERTENECE A OTRA EECC | 7 | 0 |
| `105` | ERROR DE EVIDENCIA - ERROR AL DESCARGAR LAS EVIDENCIAS | 7 | 0 |
| `106` | ERROR DE EVIDENCIA - NO SE PUEDE ABRIR FORMATO RAR | 7 | 0 |
| `107` | ERROR DE EVIDENCIA - EVIDENCIAS ERRONEAS | 7 | 0 |
| `108` | ACTA DE CERTIFICACION EN BLANCO | 7 | 0 |
| `109` | ACTA DE CERTIFICACION SIN FIRMA | 7 | 0 |
| `110` | ERROR EN ACTA - EL PXQ DIFERENTE AL SRM | 7 | 0 |
| `111` | REPORTE FOTOGRAFICO SIN GEOREFERENCIACION | 7 | 0 |
| `112` | CIERRE TECNICO - COORDINAR CON GETEC LA LIBERACION | 7 | 0 |
| `113` | IMPORTE Y/O PXQ DEL ACTA ES DIFERENTE AL SRM | 7 | 0 |
| `114` | REVISION DE ACTAS | 7 | 0 |
| `115` | CONTRATO MARCO - PRECIARO NO SE ENCUENTRA ACTUALIZADO | 7 | 0 |
| `116` | ERROR DE CATALOGO - EL PRECIO DE LA PARTIDA ES DIFERENTE AL SRM | 7 | 0 |
| `117` | ERROR DE CATALOGO - NO EXISTE CATALOGO CARGADO EN SRM | 7 | 0 |
| `118` | FALTA PRESUPUESTO - RECORTE PRESUPUESTAL | 7 | 0 |
| `119` | CONTRATO MARCO - VENCIDO | 7 | 0 |
| `120` | PEP 1 - SIN PPTO | 7 | 0 |
| `121` | PEP 2 - CON BLOQUEO | 7 | 0 |
| `122` | PEP 2 - CON CIERRE TECNICO | 7 | 0 |
| `123` | ERROR FORMATO EXCEL - EL PRECIO DEL FORMATO ES INCORRECTO | 7 | 0 |
| `124` | ERROR FORMATO EXCEL - EXISTEN POSICIONES VACIAS | 7 | 0 |
| `125` | ERROR FORMATO EXCEL - EL PXQ DIFERENTE AL SRM | 7 | 0 |
| `126` | ERROR SAP - CONTRATO MARCO VENCIDO | 7 | 0 |
| `127` | ERROR SAP - CIERRE TECNICO (COORD CON GETEC) ANULACIONES | 7 | 0 |
| `128` | TRATAMIENTO POR EDICION - ORDEN DE COMPRA BOLSA | 7 | 0 |
| `129` | ORDEN DE COMPRA CERTIFICADA | 7 | 0 |
| `130` | CECO/CUENTA CONTABLE/AREA FUNCIONAL - NO EXISTE | 7 | 0 |
| `131` | NUMERO DE MATERIAL ERRADO/VACIO | 7 | 0 |
| `132` | SOLICITUD SIN LINEA OPEX ERRADO/VACIO | 7 | 0 |
| `133` | SOLICITUD SIN MES DE SERVICIO | 7 | 0 |
| `134` | SOLICITUD NO ENVIADA AL ROBOT | 7 | 0 |
| `135` | FALTA PRESUPUESTO - PEP1 POR TIPO DE CAMBIO | 7 | 0 |
| `136` | PEP SIN PPTO - OC IMPUTADA EN AÑO ANTERIOR CON PEP CORRECTA | 7 | 0 |
| `137` | PEP SIN PPTO - OC IMPUTADA EN AÑO ANTERIOR CON PEP INCORRECTA | 7 | 0 |
| `138` | PEP EN NEGATIVO - OC IMPUTADA EN AÑO EN CURSO CON PEP CORRECTA | 7 | 0 |
| `139` | PEP EN NEGATIVO - OC IMPUTADA EN AÑO EN CURSO CON PEP INCORRECTA | 7 | 0 |
| `140` | ROBOT - CODIGO MATERIAL VACIO | 8 | 0 |
| `141` | ROBOT - ERROR PRECIO UNITARIO | 8 | 0 |
| `142` | ROBOT - IMPORTE TOTAL CALCULADO DEL SRM ES DIFERENTE AL HUBLEAN | 8 | 0 |
| `143` | ROBOT - SUPERA IMPORTE ADJUDICADO DEL CONTRATO MARCO | 8 | 0 |
| `144` | ROBOT - CIERRE TECNICO + FALTA PPTO | 8 | 0 |
| `145` | ROBOT - BLOQUEADO + FALTA PPTO | 8 | 0 |
| `146` | ROBOT - CIERRE TECNICO (COORD CON GETEC) | 8 | 0 |
| `147` | ROBOT - BLOQUEADO (COORD CON GETEC) | 8 | 0 |
| `148` | ROBOT - FALTA PRESUPUESTO | 8 | 0 |
| `149` | ROBOT - AUTORIZACION EN CURSO | 8 | 0 |
| `150` | ROBOT - NO SE HAN ENCONTRADO RESULTADOS | 8 | 0 |
| `151` | ROBOT - PEP NO EXISTE | 8 | 0 |
| `152` | ROBOT - NO SE PUDO EDITAR LA OC | 8 | 0 |
| `153` | ROBOT - AUTORIZACION RECHAZADA | 8 | 0 |
| `154` | ROBOT - GRABADO EN PROCESO | 8 | 0 |
| `155` | ROBOT - POSIBLE ERROR POR TIPO DE CAMBIO O INCIDENCIA | 8 | 0 |
| `156` | ROBOT - ERROR EDICION - CANTIDAD CERO | 8 | 0 |
| `157` | ROBOT - DATOS DE LA SOLICITUD VACIA | 8 | 0 |
| `158` | ROBOT - ERROR COMBINATORIA OPEX | 8 | 0 |
| `159` | ROBOT - LLAVE PRESUPUESTAL INVALIDA | 8 | 0 |
| `160` | ROBOT - TRANSACCION EXITOSA | 8 | 0 |
| `161` | ROBOT - ERROR AL GRABAR PEDIDO | 8 | 0 |
| `162` | ROBOT - NO SE GRABARON DATOS A CAUSA DE ERRORES | 8 | 0 |
| `163` | ROBOT - OC YA CERTIFICADA | 8 | 0 |
| `164` | ROBOT - CUENTA CONTABLE DE ARCHIVO DIFERENTE A SAP | 8 | 0 |
| `165` | ROBOT - ERROR SAP SRM NO TIPIFICADO, POR FAVOR REVISAR LA SOLICITUD | 8 | 0 |
| `166` | EN EVALUACION PRESUPUESTAL | 7 | 0 |
| `167` | FALTA DE PRESUPUESTO - BANDEJA VALIDACIÓN | 7 | 0 |
| `168` | EN ESPERA DE APROBACION | 7 | 0 |
| `169` | FECHA PREVISTA DE EJECUCION NO COINCIDE CON FECHA DE EVIDENCIA | 7 | 0 |
| `170` | ANULACION SIN SUSTENTO Y/O SUSTENTO INCOMPLETO | 7 | 0 |
| `171` | EDICION MAYOR AL 20% (PENDIENTE ENVIO DE SUSTENTO) | 7 | 0 |
| `172` | EL EMPLAZAMIENTO DE LA EVIDENCIA FOTOGRAFICA ES DIFERENTE AL DEL ACTA | 7 | 0 |
| `173` | OC - CON STATUS LIBERACION RECHAZADA (Sin ppto) | 7 | 0 |
| `174` | EXISTE UN CAMPO VACIO EN LA SOLICITUD | 7 | 0 |
| `175` | CUENTA CONTABLE DEL ARCHIVO DIFERENTE A SAP | 7 | 0 |
| `176` | PII - CONFORME INSPECCIÓN EN CAMPO | 7 | 0 |
| `177` | PII - Evidencia fotográfica insuficiente | 7 | 0 |
| `178` | PII - Evidencia fotográfica inconsistente | 7 | 0 |
| `179` | PII - La documentación (planos, acta, etc no corresponde con lo encontrado en campo). | 7 | 0 |
| `180` | PII - No se tiene sustento del PxQ detallado por actividad o item | 7 | 0 |
| `181` | PII - Cantidad de materiales certificados supera a lo ejecutado en campo | 7 | 0 |
| `182` | PII - Incumplimiento de especificaciones técnicas | 7 | 0 |
| `183` | PII - Ejecución de obras que no cumplen con el estándar requerido o inconclusa. | 7 | 0 |
| `184` | PII - Materiales que no cumplen con el estándar requerido (material homologado). | 7 | 0 |
| `185` | PII - Ejecución de obras que no cumplan normas técnicas | 7 | 0 |
| `186` | PII - Actividades certificadas sin cierre o regularización | 7 | 0 |
| `187` | PII - Pendientes o condiciones que generan riesgo técnico | 7 | 0 |
| `188` | PII - Pendientes o condiciones que generan riesgo económico | 7 | 0 |
| `189` | PII - Pendientes o condiciones que generan riesgo operativo | 7 | 0 |
| `190` | PII: PLAN INTEGRAL DE INSPECCIONES | 7 | 0 |

---

## 8. Contratos Padre (`contrato_padre.id_contrato_padre`)

> **Definicion:** Catalogo macro de contratos padre marco para la gestion de proyectos y servicios en Mas Despliegue.

| ID (`id_contrato_padre`) | Nombre Contrato Padre | Fecha Registro | Estado |
|---|---|---|---|
| `1` | **SBE** | 2021-11-08 13:46:14 | Activo (1) |
| `2` | **RAN** | 2021-11-08 13:46:14 | Activo (1) |
| `3` | **GEN** | 2021-11-08 13:47:51 | Activo (1) |
| `4` | **REN-SERVICIOS** | 2021-11-10 16:25:56 | Activo (1) |
| `5` | **REN-SUMINISTROS** | 2021-11-10 16:26:12 | Activo (1) |
| `6` | **FLM** | 2021-11-10 16:26:31 | Activo (1) |
| `7` | **CAB** | 2021-11-10 16:27:21 | Activo (1) |
| `8` | **BB** | 2021-11-10 16:32:51 | Activo (1) |
| `9` | **AA** | 2021-11-10 16:33:05 | Activo (1) |
| `10` | **FZA** | 2021-11-10 16:33:58 | Activo (1) |
| `11` | **INFRA** | 2021-11-10 16:34:15 | Activo (1) |
| `12` | **RNI** | 2022-02-16 16:43:00 | Activo (1) |
| `13` | **BUCLE** | 2022-02-28 10:05:00 | Activo (1) |
| `14` | **MW- HARDWARE Y SERVICIOS** | 2022-04-18 13:27:00 | Activo (1) |
| `15` | **REN - SUM Y SERV** | 2022-09-09 17:01:39 | Activo (1) |
| `16` | **TRANSPORTE** | 2023-03-24 10:43:46 | Activo (1) |
| `17` | **CORE IP** | 2023-07-13 15:44:18 | Activo (1) |
| `18` | **ENERGIA** | 2024-02-13 10:42:48 | Activo (1) |
| `19` | **FITEL** | 2024-04-12 14:17:36 | Activo (1) |
| `20` | **PROYECTOS** | 2024-04-18 08:34:33 | Activo (1) |
| `21` | **OLT** | 2024-05-23 16:30:00 | Activo (1) |
| `22` | **SOFTWARE** | 2024-05-23 16:30:00 | Activo (1) |
| `23` | **SEGURIDAD** | 2024-06-21 11:22:04 | Activo (1) |
| `24` | **SWAP** | 2024-09-03 15:02:32 | Activo (1) |
| `25` | **UPS** | 2024-10-07 13:17:35 | Activo (1) |
| `26` | **USUARIO DE CAJAS** | 2024-10-24 22:04:07 | Activo (1) |
| `27` | **INSTRUMENTOS DE MEDICION** | 2024-11-15 14:19:12 | Activo (1) |
| `28` | **PATRULLAJE Y REACCION** | 2025-04-24 21:05:40 | Activo (1) |
| `29` | **JLR TELECOM S.A.C.** | 2025-09-02 17:48:02 | Activo (1) |
| `30` | **TECNOLOGIA** | 2026-01-09 16:42:47 | Activo (1) |
| `31` | **STC** | 2026-02-16 21:38:05 | Activo (1) |
| `32` | **BYS IPT** | 2026-04-07 19:28:02 | Activo (1) |

---

## 9. Asignacion de Contratos Padre por Empresa Colaboradora (`contra_padre_x_empresacolab`)

> **Definicion:** Matriz relacional que asocia cada Contrato Padre con las Empresas Colaboradoras (EE.CC.) habilitadas para ejecutar obras bajo dicho marco contractual.

| ID Padre | Nombre Contrato Padre | Total EECCs | IDs Empresas Colaboradoras (`idEmpresaColab`) |
|---|---|:---:|---|
| `1` | **SBE** | 8 | 1, 13, 14, 15, 45, 46, 50, 273 |
| `2` | **RAN** | 4 | 9, 15, 18, 491 |
| `3` | **GEN** | 2 | 28, 43 |
| `4` | **REN-SERVICIOS** | 2 | 22, 23 |
| `5` | **REN-SUMINISTROS** | 2 | 22, 23 |
| `6` | **FLM** | 4 | 4, 9, 10, 24 |
| `7` | **CAB** | 2 | 9, 25 |
| `8` | **BB** | 4 | 9, 25, 26, 40 |
| `9` | **AA** | 4 | 25, 27, 42, 57 |
| `10` | **FZA** | 11 | 9, 25, 29, 39, 40, 41, 43, 51, 58, 66, 492 |
| `11` | **INFRA** | 3 | 30, 44, 47 |
| `12` | **RNI** | 1 | 36 |
| `13` | **BUCLE** | 6 | 1, 2, 3, 4, 10, 11 |
| `14` | **MW- HARDWARE Y SERVICIOS** | 1 | 37 |
| `15` | **REN - SUM Y SERV** | 2 | 9, 23 |
| `16` | **TRANSPORTE** | 4 | 9, 37, 307, 493 |
| `17` | **CORE IP** | 4 | 9, 29, 49, 307 |
| `18` | **ENERGIA** | 1 | 10 |
| `19` | **FITEL** | 3 | 9, 39, 51 |
| `20` | **PROYECTOS** | 1 | 52 |
| `21` | **OLT** | 1 | 54 |
| `22` | **SOFTWARE** | 1 | 55 |
| `23` | **SEGURIDAD** | 2 | 56, 65 |
| `24` | **SWAP** | 1 | 9 |
| `25` | **UPS** | 1 | 9 |
| `26` | **USUARIO DE CAJAS** | 1 | 59 |
| `27` | **INSTRUMENTOS DE MEDICION** | 5 | 60, 61, 62, 63, 67 |
| `28` | **PATRULLAJE Y REACCION** | 1 | 64 |
| `30` | **TECNOLOGIA** | 311 | 1, 3, 9, 10, 18, 24, 29, 45, 46, 50, 53, 59, 64, 189, 190, 191, 192, 193, 194, 195, 196, 197, 198, 199, 200, 201, 202, 203, 204, 205, 206, 207, 208, 209, 210, 211, 212, 213, 214, 215, 216, 217, 218, 219, 220, 221, 222, 223, 224, 225, 226, 227, 228, 229, 230, 231, 232, 233, 234, 235, 236, 237, 238, 239, 240, 241, 242, 243, 244, 245, 246, 247, 248, 249, 250, 251, 252, 253, 254, 255, 256, 257, 258, 259, 260, 262, 263, 264, 265, 266, 267, 268, 269, 270, 271, 272, 273, 274, 275, 276, 277, 278, 279, 280, 281, 282, 283, 284, 285, 286, 287, 288, 289, 290, 291, 292, 293, 294, 295, 296, 297, 298, 299, 300, 302, 303, 304, 305, 306, 308, 309, 310, 311, 312, 313, 314, 315, 316, 317, 318, 319, 320, 321, 322, 323, 324, 325, 326, 327, 328, 329, 330, 331, 332, 333, 334, 335, 336, 337, 338, 339, 340, 341, 342, 343, 344, 345, 346, 347, 348, 349, 350, 351, 352, 353, 354, 355, 356, 357, 358, 359, 360, 361, 362, 363, 364, 365, 366, 367, 368, 369, 370, 371, 372, 373, 374, 375, 376, 377, 378, 379, 380, 381, 382, 383, 384, 385, 386, 387, 388, 389, 390, 391, 392, 393, 394, 395, 396, 397, 398, 399, 400, 401, 402, 403, 404, 405, 406, 407, 408, 409, 410, 411, 412, 413, 414, 415, 416, 417, 418, 419, 420, 421, 422, 423, 424, 425, 426, 427, 428, 429, 430, 431, 432, 433, 434, 435, 436, 437, 438, 439, 440, 441, 442, 443, 444, 445, 446, 447, 448, 449, 450, 451, 452, 453, 454, 455, 456, 457, 458, 459, 460, 461, 462, 463, 464, 465, 466, 467, 468, 469, 470, 471, 472, 473, 474, 475, 476, 477, 478, 479, 480, 481, 483, 484, 485, 486, 487, 488, 489, 490 |
| `31` | **STC** | 5 | 1, 2, 3, 10, 11 |
| `32` | **BYS IPT** | 1 | 301 |

---

## 10. Catalogo de Contratos Marco y Contratos Especificos (`contrato.id_contrato`)

> **Definicion:** Detalle de los contratos marco y contratos especificos registrados en el sistema, vinculados a su Contrato Padre, numero SAP de Contrato Marco, vigencia, moneda y EE.CC. adjudicada.

| ID (`id_contrato`) | Nombre Contrato | Contrato Padre | Contrato Marco SAP | Vigencia | Moneda | ID EECC | Estado |
|---|---|---|---|---|:---:|:---:|:---:|
| `1` | BUCLE | 13 - BUCLE | 3300187683 | (01-08-19 al 31-07-23) | PEN | 1 | Activo |
| `2` | SBE-2021 | 1 - SBE | 3300217039 | (01-04-23 al 31-12-23) | PEN | 14 | Inactivo |
| `3` | RAN | 2 - RAN | 3300187576 | (18-07-19 al 31-12-22) | USD | 9 | Inactivo |
| `4` | CONTRATO 3 |  | - | - | - | - | Activo |
| `5` | BATERIA HUAWEI |  | - | - | - | - | Activo |
| `6` | SBE-2020 | 1 - SBE | 3300155895 | (01-04-23 al 31-12-23) | PEN | 15 | Inactivo |
| `7` | SBE-2021 | 1 - SBE | 3300217037 | (01-04-23 al 31-12-23) | PEN | 15 | Inactivo |
| `8` | SBE-2021 | 1 - SBE | 3300217038 | (01-04-23 al 31-12-23) | PEN | 13 | Inactivo |
| `9` | SBE-2020 | 1 - SBE | 3300155897 | (01-04-23 al 31-12-23) | PEN | 14 | Inactivo |
| `10` | SBE-2020 | 1 - SBE | 3300155898 | (01-04-23 al 31-12-23) | PEN | 13 | Inactivo |
| `11` | RAN | 2 - RAN | 3300187577 | (18-07-19 al 31-12-22) | USD | 18 | Inactivo |
| `12` | RAN | 2 - RAN | 3300187578 | (18-07-19 al 31-12-22) | USD | 15 | Inactivo |
| `13` | RAN | 2 - RAN | 3300187579 | (18-07-19 al 31-12-22) | PEN | 9 | Inactivo |
| `14` | RAN | 2 - RAN | 3300187581 | (18-07-19 al 31-12-22) | PEN | 18 | Inactivo |
| `15` | RAN | 2 - RAN | 3300187580 | (18-07-19 al 31-12-22) | PEN | 15 | Inactivo |
| `16` | REN-SERVICIOS | 4 - REN-SERVICIOS | 3300160209 | (29-08-18 al 31-12-21) | PEN | 22 | Inactivo |
| `17` | REN-SERVICIOS | 4 - REN-SERVICIOS | 3300160210 | (29-08-18 al 31-12-21) | PEN | 23 | Inactivo |
| `18` | REN-SUMINISTROS | 5 - REN-SUMINISTROS | 3300160211 | (29-08-18 al 31-12-21) | USD | 22 | Inactivo |
| `19` | REN-SUMINISTROS | 5 - REN-SUMINISTROS | 3300160212 | (29-08-18 al 31-12-21) | USD | 23 | Inactivo |
| `20` | FLM | 6 - FLM | 3300206787 | (01-10-20 al 31-12-23) | PEN | 4 | Activo |
| `21` | FLM | 6 - FLM | 3300206788 | (01-10-20 al 31-12-23) | PEN | 24 | Inactivo |
| `22` | CAB | 7 - CAB | 3300214729 | (05-03-21 al 31-12-21) | USD | 25 | Inactivo |
| `23` | CAB | 7 - CAB | 3300214730 | (05-03-21 al 31-12-21) | USD | 9 | Inactivo |
| `24` | BB | 8 - BB | 3300214764 | (05-03-21 al 31-12-21) | USD | 25 | Inactivo |
| `25` | BB | 8 - BB | 3300214765 | (05-03-21 al 31-12-21) | USD | 9 | Inactivo |
| `26` | BB | 8 - BB | 3300214766 | (05-03-21 al 31-12-21) | USD | 26 | Inactivo |
| `27` | CIME | 9 - AA | 3300214841 | (12-03-21 al 31-12-21) | USD | 27 | Inactivo |
| `28` | GEN | 3 - GEN | 3300219364 | (27-05-21 al 31-12-21) | PEN | 28 | Inactivo |
| `29` | FZA | 10 - FZA | 3300238953 | (31-05-22 al 31-12-22) | USD | 29 | Inactivo |
| `30` | FZA | 10 - FZA | 3300243252 | (10-08-22 al 31-12-22) | USD | 39 | Activo |
| `31` | INFRA | 11 - INFRA | 3300221962 | (09-08-21 al 31-12-21) | PEN | 30 | Inactivo |
| `32` | FLM | 6 - FLM | 3300120245 | (01-09-19 al 31-03-21) | PEN | 4 | Inactivo |
| `33` | FLM | 6 - FLM | 3300120247 | (01-01-19 al 31-03-21) | PEN | 9 | Inactivo |
| `34` | BB | 8 - BB | 3300170138 | (21-01-19 al 31-12-20) | USD | 9 | Inactivo |
| `35` | RNI | 12 - RNI | 3300207750 | (01-01-21 al 31-12-22) | PEN | 36 | Inactivo |
| `36` | FLM | 6 - FLM | 33002067882 | (01-01-2022 al 31-12-2022) | PEN | 24 | Inactivo |
| `37` | BUCLE | 13 - BUCLE | 3300187681 | (01-08-19 al 31-07-23) | PEN | 2 | Activo |
| `38` | BUCLE | 13 - BUCLE | 3300187680 | (01-08-19 al 31-07-23) | PEN | 3 | Activo |
| `39` | BUCLE | 13 - BUCLE | 3300187682 | (01-08-19 al 31-07-23) | PEN | 4 | Activo |
| `40` | BUCLE | 13 - BUCLE | 3300187679 | (01-08-19 al 31-07-23) | PEN | 10 | Activo |
| `41` | BUCLE | 13 - BUCLE | 3300193931 | (01-08-19 al 31-07-23) | PEN | 11 | Activo |
| `42` | MW- HARDWARE Y SERVICIOS | 14 - MW- HARDWARE Y SERVICIOS | 3300221729 | (02-08-21 al 30-06-22) | USD | 37 | Inactivo |
| `43` | CIME | 9 - AA | 3300238465 | (01-05-2022 al 30-06-23) | USD | 27 | Inactivo |
| `44` | BB | 8 - BB | 3300242154 | (19-07-22 al 31-12-22) | USD | 9 | Inactivo |
| `45` | BATERIAS-DELTA-SUMINISTRO Y SERVICIOS | 8 - BB | 3300240940 | (21-06-22 al 31-12-22) | USD | 40 | Activo |
| `46` | FUERZA-VERTIV-Suministro y servicios-PAC | 10 - FZA | 3300243259 | (16-08-22 al 31-12-22) | USD | 41 | Activo |
| `47` | AA | 9 - AA | 3300238463 | (01-05-2022 al 31-12-22) | USD | 42 | Activo |
| `48` | BATERIAS_G2-VERTIV_MDR Y SALAS CRITICAS | 8 - BB | 3300242287 | (25-07-22 al 31-12-22) | USD | 40 | Inactivo |
| `49` | RENOVABLES_G2-NW_MDR Y SALAS CRITICAS | 15 - REN - SUM Y SERV | 3300243513 | (23-08-22 al 31-12-22) | USD | 23 | Inactivo |
| `50` | GENERADORES_G2-NW_MDR y Salas Criticas  | 3 - GEN | 3300244213 | (12-09-22 al 31-12-22) | USD | 28 | Inactivo |
| `51` | GENERADORES_G2-NW_MDR y Salas Criticas | 3 - GEN | 3300244266 | (12-09-22 al 31-12-22) | USD | 43 | Inactivo |
| `52` | MANTENIMIENTO SISTEMAS ELECTRÃ“NICOS SEG. | 11 - INFRA | 3300213535 | (01-01-21 al 30-06-23) | PEN | 44 | Activo |
| `53` | RENOVABLES_G2-NW_MDR Y SALAS CRITICAS | 15 - REN - SUM Y SERV | 3300244298 | (23-08-22 al 31-12-23) | USD | 23 | Activo |
| `54` | RAN | 2 - RAN | 3000000001 | (21-10-22 al 31-12-24) | USD | 18 | Activo |
| `55` | FUERZA-VERTIV-SUMINISTRO Y SERVICIOS-PAC | 10 - FZA | 3300243260 | (11-08-22 al 31-12-22) | USD | 29 | Inactivo |
| `56` | FLM | 6 - FLM | 33002067883 | (01-10-2020 al 31-12-2023) | PEN | 24 | Activo |
| `57` | TRANSPORTE | 16 - TRANSPORTE | 3300241841 | (23-02-10 al 31-12-23) | USD | 9 | Activo |
| `58` | SBE-2023 | 1 - SBE | 3300254064 | (01-04-23 al 31-12-23) | PEN | 14 | Inactivo |
| `59` | SBE-2023 | 1 - SBE | 3300254012 | (01-04-23 al 31-12-23) | PEN | 45 | Inactivo |
| `60` | SBE-2023 | 1 - SBE | 3300254063 | (01-04-23 al 31-12-23) | PEN | 13 | Inactivo |
| `61` | SBE-2023 | 1 - SBE | 3300254062 | (01-04-23 al 31-12-23) | PEN | 46 | Inactivo |
| `62` | GENERADORES-FYF-AMPLIACION OVERLAY | 3 - GEN | 3300254157 | (01-05-22 al 31-12-23) | USD | 43 | Activo |
| `63` | BATERÃAS LITIO_MATRIZ DE RIESGO | 8 - BB | 3300254603 | (01-05-22 al 31-12-23) | USD | 9 | Activo |
| `64` | AA_MATRIZ DE RIESGO | 9 - AA | 3300254934 | (17-04-23 al 31-12-23) | USD | 27 | Activo |
| `65` | FUERZA MATRIZ DE RIESGO 2023 | 10 - FZA | 3300254821 | (17-04-23 al 31-12-23) | USD | 29 | Activo |
| `66` | 4G - PerÃº - Multipais RAN Ericsson - Sum | 2 - RAN | 3300244319 | (20-09-22 al 31-12-24) | USD | 15 | Activo |
| `67` | 4G - PerÃº - Multipais RAN Ericsson - Ser | 2 - RAN | 3300244364 | (20-09-22 al 31-12-24) | PEN | 15 | Activo |
| `68` | Nva AdjudicaciÃ³n por servicios FM | 11 - INFRA | 3300245460 | (01-11-22 al 31-10-23) | PEN | 47 | Activo |
| `69` | PER-CABINAS_HUAWEI_ADELANTO 2023 | 7 - CAB | 3300253381 | (03-03-23 al 31-12-23) | USD | 9 | Activo |
| `70` | CORE IP | 17 - CORE IP | 3300243566 | (12-08-22 al 31-12-23) | USD | 9 | Activo |
| `71` | 4G - PERÃš - MULTIPAIS RAN HUAWEI - SUMIN | 2 - RAN | 3300243771 | (20-09-22 al 31-12-24) | USD | 9 | Inactivo |
| `72` | 4G - PerÃº - Multipais RAN Nokia | 2 - RAN | 3300244371 | (20-09-22 al 31-12-24) | USD | 18 | Activo |
| `73` | 4G - PerÃº - Multipais RAN Huawei - Servi | 2 - RAN | 3300243553 | (20-09-22 al 31-12-24) | PEN | 9 | Activo |
| `74` | CORE IP | 17 - CORE IP | 3300216865 | (13-04-21 al 04-04-25) | PEN | 49 | Activo |
| `75` | CG647 - Nuevo Contrato de Energia | 18 - ENERGIA | 3300266284 | (01-11-23 al 31-12-24) | PEN | 10 | Activo |
| `76` | CG1681 - Sum_Fitel TyH - Sensores | 7 - CAB | 3300270503 | (30-01-24 al 31-12-24) | USD | 9 | Activo |
| `77` | SBE-2024 | 1 - SBE | 3300270925 | (16-02-24 al 31-12-24) | PEN | 45 | Inactivo |
| `78` | SBE-2024 | 1 - SBE | 3300270926 | (16-02-24 al 31-12-24) | PEN | 46 | Activo |
| `79` | SBE-2024 | 1 - SBE | 3300270927 | (16-02-24 al 31-12-24) | PEN | 1 | Inactivo |
| `80` | SBE-2024 | 1 - SBE | 3300270984 | (16-02-24 al 31-12-24) | PEN | 50 | Inactivo |
| `81` | CG1916 - Sum_Cuadro-de-fuerza-NOC | 10 - FZA | 3300270787 | (01-02-24 al 31-12-24) | USD | 9 | Activo |
| `82` | CG1901 - Serv_Upgrade-controlador Huawei | 10 - FZA | 3300270838 | (12-02-24 al 30-06-24) | USD | 9 | Activo |
| `83` | CG2008 - Sum_Software_Upgrade-controlado | 10 - FZA | 3300271141 | (20-02-24 al 30-06-24) | USD | 9 | Activo |
| `84` | CG2286 - Sum_Cabinas_Yaku | 7 - CAB | 3300272343 | (18-03-24 al 31-12-25) | USD | 9 | Activo |
| `85` | CG2158 - Serv_Fitel-TTA-TyH - parte 2 | 19 - FITEL | 3300272546 | (01-01-24 al 31-12-24) | USD | 39 | Activo |
| `86` | CG2158 - Serv_Fitel-TTA-TyH - parte 2 | 19 - FITEL | 3300272547 | (01-01-24 al 31-12-24) | USD | 51 | Activo |
| `87` | CG2493 - Sum_Cuadro-de-fuerza-Pimentel | 10 - FZA | 3300272637 | (03-04-24 al 31-12-24) | USD | 29 | Activo |
| `88` | CENTRO DE GESTIÃ“N DE SOPORTE | 20 - PROYECTOS | 3300213346 | (01-02-21 al 31-12-24) | PEN | 52 | Activo |
| `89` | CG969 - Generadores-TTA_MdR24 | 3 - GEN | 3300270986 | (01-04-24 al 31-12-24) | USD | 43 | Activo |
| `90` | CG2158 - Serv_Fitel-TTA-TyH - parte 2 | 19 - FITEL | 3300272177 | (01-01-24 al 31-12-24) | USD | 51 | Activo |
| `91` | CG1490 - Combinadores IndependizaciÃ³n OLT | 21 - OLT | 3300270527 | (01-01-24 al 31-12-24) | USD | 54 | Activo |
| `92` | CG1612 - Licencias BLuesprim | 22 - SOFTWARE | 3300270609 | (01-01-24 al 31-12-26) | USD | 55 | Activo |
| `93` | SERVICIOS FIJOS DE SEG.JUL2023 A JUN2026 | 23 - SEGURIDAD | 3300260661 | (01-07-23 al 30-06-26) | PEN | 56 | Activo |
| `94` | CG1862 -Sum e Inst Equipos de Climatizac | 9 - AA | 3300276745 | (01-05-24 al 31-12-24) | USD | 27 | Activo |
| `95` | CG1862 -Sum e Inst Equipos de Climatizac | 9 - AA | 3300274235 | (01-05-24 al 31-12-24) | USD | 25 | Inactivo |
| `96` | CG1862 -Sum e Inst Equipos de Climatizac | 9 - AA | 3300274236 | (01-05-24 al 31-12-24) | USD | 57 | Inactivo |
| `97` | CG1917 - Sum e Inst BaterÃ­as OPZV_Parte | 8 - BB | 3300273946 | (08-05-24 al 29-06-24) | USD | 40 | Activo |
| `98` | CG2274 - Servicios Generales EnergÃ­a_Mdr | 10 - FZA | 3300273912 | (23-04-24 al 30-12-21) | USD | 58 | Activo |
| `99` | CG2274 - Servicios Generales EnergÃ­a_Mdr | 10 - FZA | 3300273896 | (23-04-24 al 30-12-21) | USD | 51 | Activo |
| `100` | SERVICIOS EVENTUALES SEG.JUL2023-JUN2026 | 23 - SEGURIDAD | 3300260659 | (01-07-23 al 30-06-26) | PEN | 56 | Activo |
| `101` | MICROWAVES | 16 - TRANSPORTE | 3300275871 | (30-06-24 al 30-06-25) | USD | 9 | Activo |
| `102` | MICROWAVES | 16 - TRANSPORTE | 3300275870 | (30-06-24 al 30-06-25) | USD | 37 | Inactivo |
| `103` | CG1862 -SUM E INST EQUIPOS DE CLIMATIZAC | 9 - AA | 3300276746 | (30-04-24 al 30-12-24) | USD | 25 | Activo |
| `104` | FLM - HUAWEI | 6 - FLM | 3300270146 | (30-08-24 al 30-12-27) | PEN | 9 | Activo |
| `105` | (i) FLM - HUAWEI | 6 - FLM | 330027014 | (30-08-24 al 30-12-27) | PEN | 9 | Inactivo |
| `106` | FLM - COMFICA | 6 - FLM | 3300270145 | (30-08-24 al 30-12-27) | PEN | 10 | Activo |
| `107` | CG1862 -SUM E INST EQUIPOS DE CLIMATIZAC | 9 - AA | 3300276744 | (30-04-24 al 30-12-24) | USD | 57 | Activo |
| `108` | 4G - PERÃš - MULTIPAIS SAWP HUAWEI - SUMIN | 24 - SWAP | 3300243771 | (02-09-24 al 30-12-27) | USD | 9 | Activo |
| `109` | SUM_UPS_DELTA | 10 - FZA | 3300273477 | (31-08-24 al 30-12-25) | USD | 40 | Activo |
| `110` | ANTENAS_HUAWEI_4Q_2024 | 24 - SWAP | 3300274082 | (25-09-24 al 30-12-24) | USD | 9 | Activo |
| `111` | SUM_FOTOVOLTAICO_HUAWEI | 19 - FITEL | 3300276240 | (25-09-24 al 30-12-25) | USD | 9 | Activo |
| `112` | SUM-UPS-DELTA | 10 - FZA | 3300278146 | (29-09-24 al 30-12-24) | USD | 40 | Activo |
| `113` | SUMINISTRO MODULOS DE UPS | 15 - REN - SUM Y SERV | 3300276414 | (06-01-24 al 30-10-25) | USD | 9 | Activo |
| `114` | SUMINISTRO MODULOS DE UPS | 25 - UPS | 3300276414 | (06-10-24 al 30-10-25) | USD | 9 | Inactivo |
| `115` | RENOVABLES_ENERQUIMICA | 15 - REN - SUM Y SERV | 3300275121 | (09-10-24 al 30-10-25) | USD | 23 | Activo |
| `116` | CERTIFICACIONES CUSTODIA | 26 - USUARIO DE CAJAS | 3300226648 | (08-12-21 al 29-09-26) | PEN | 59 | Activo |
| `117` | ALCANCE | 6 - FLM | 3300277885 | (23-10-24 al 30-10-25) | PEN | 24 | Activo |
| `118` | SERVICIOS INST. SWAP 2024 | 24 - SWAP | 3300279003 | (12-11-24 al 29-11-25) | USD | 9 | Activo |
| `119` | SUMINISTRO DE INSTRUMENTOS DE  MEDICIÃ³N | 27 - INSTRUMENTOS DE MEDICION | 3300277952 | (04-09-24 al 30-12-24) | USD | 60 | Activo |
| `120` | ANTENAS HUAWEI SWAP 2025 | 24 - SWAP | 3300279776 | (24-11-24 al 30-12-25) | USD | 9 | Activo |
| `121` | MAQUETA ACCESO FIJO FTTH 2024 | 27 - INSTRUMENTOS DE MEDICION | 3300279482 | (14-11-24 al 15-11-25) | USD | 61 | Activo |
| `122` | MAQUETA ACEESO FIJO FTTH 24 | 27 - INSTRUMENTOS DE MEDICION | 3300279442 | (14-11-24 al 29-11-25) | USD | 62 | Activo |
| `123` | MAQUETA ACEESO FIJO FTTH 24 | 27 - INSTRUMENTOS DE MEDICION | 3300279453 | (14-11-24 al 29-11-25) | USD | 63 | Activo |
| `124` | MAQUETA ACEESO FIJO FTTH 24 | 27 - INSTRUMENTOS DE MEDICION | 3300279441 | (19-11-24 al 29-11-25) | USD | 60 | Activo |
| `125` | HG CONSULTORES SAC - PATRULLAJE Y REACCIÃ³N - TDP | 28 - PATRULLAJE Y REACCION | 3000082410 | (22-04-25 al 30-12-25) | PEN | 64 | Inactivo |
| `126` | OBRAS DE SEGURIDAD | 23 - SEGURIDAD | 3300278687 | (15-05-25 al 30-12-25) | PEN | 65 | Activo |
| `127` | VIGILANCIA - TDP | 23 - SEGURIDAD | 3300278686 | (15-05-25 al 30-12-25) | PEN | 65 | Activo |
| `128` | LARI 2025 | 13 - BUCLE | 3300283124 | (31-12-24 al 30-12-25) | PEN | 2 | Activo |
| `129` | INSTALACION TTA | 3 - GEN | 3300288327 | (21-07-25 al 30-12-25) | USD | 43 | Activo |
| `130` | BRIGHTCELL | 17 - CORE IP | 3300283545 | (31-05-25 al 30-12-25) | PEN | 49 | Activo |
| `131` | TEMPEL PERU SAC | 10 - FZA | 3300293109 | (21-08-25 al 30-12-25) | PEN | 66 | Activo |
| `132` | JLR TELECOM S.A.C. | 27 - INSTRUMENTOS DE MEDICION | 3300291149 | (01-09-25 al 30-12-25) | PEN | 67 | Activo |
| `133` | HG CONSULTORES SAC | 28 - PATRULLAJE Y REACCION | 23035822 | (30-06-23 al 29-06-26) | PEN | 64 | Activo |
| `134` | CIME COMERCIAL S.A. | 9 - AA | 3300293785 | (02-10-25 al 29-12-25) | USD | 27 | Activo |
| `135` | CG1145 - EVOLUTIVOS ONBASE | 30 - TECNOLOGIA | 3300272435 | (2024-01-01 al 2025-31-12) | PEN | 223 | Activo |
| `136` | TP295208 19.10.2023 23:24 | 30 - TECNOLOGIA | 3300272436 | (2024-01-01 al 2025-31-12) | USD | 223 | Activo |
| `137` | CG3915 - SOPORTE PURESTORAGE | 30 - TECNOLOGIA | 3300280126 | (2024-22-07 al 2025-24-08) | USD | 232 | Activo |
| `138` | SERVICIOS AMDOCS PARA PROYECTO PMX | 30 - TECNOLOGIA | 3300244659 | (2022-01-09 al 2026-31-12) | USD | 200 | Activo |
| `139` | MANTENIMIENTO DE LICENCIAS AMDOCS | 30 - TECNOLOGIA | 3300244660 | (2022-01-09 al 2026-31-12) | USD | 200 | Activo |
| `140` | CG1720 - SUSCRIPCIONES SW 3EROS PARA TUR | 30 - TECNOLOGIA | 3300276456 | (2024-01-01 al 2026-31-12) | USD | 200 | Activo |
| `141` | CG3164 - CESIÃ³N DE CONTRATO AM AMDOC S | 30 - TECNOLOGIA | 3300277699 | (2024-01-04 al 2026-31-12) | USD | 230 | Activo |
| `142` | CG321 - RENOVACIÃ³N NEW RELIC | 30 - TECNOLOGIA | 3300264825 | (2023-01-08 al 2025-31-07) | USD | 211 | Activo |
| `143` | CG5613-RENOVACIÃ³N CONTRATO MARCO â€“ OB | 30 - TECNOLOGIA | 3300292633 | (2025-01-08 al 2027-31-07) | USD | 211 | Activo |
| `144` | CG4365-PER EXTENSIÃ³N SOPORTE ATOS 6 M | 30 - TECNOLOGIA | 3300282145 | (2025-01-01 al 2025-30-06) | EUR | 236 | Activo |
| `145` | CG4082 - SOPORTE GPON EXPRESSE 2025 | 30 - TECNOLOGIA | 3300284995 | (2025-01-01 al 2025-31-12) | USD | 240 | Activo |
| `146` | CG2706 - CARTUCHOS BACKUP - AICIONAL | 30 - TECNOLOGIA | 3300274996 | (2024-11-06 al 2026-10-06) | USD | 227 | Activo |
| `147` | CG904 - LICENCIAMIENTO REMEDY PERÃº TI | 30 - TECNOLOGIA | 3300268891 | (2023-28-12 al 2026-31-12) | USD | 217 | Activo |
| `148` | CG1672 - CM TROUBLE TICKET | 30 - TECNOLOGIA | 3300269053 | (2024-01-01 al 2025-15-03) | USD | 217 | Activo |
| `149` | NORMALIZACIÃ³N Y GEOCODIFICACIÃ³N 22-25 | 30 - TECNOLOGIA | 3300240849 | (2022-01-04 al 2025-07-07) | PEN | 196 | Activo |
| `150` | ZR/ BUSINESS ANALYTICS   NOV 2023 | 30 - TECNOLOGIA | 3300266630 | (2023-18-10 al 2025-17-10) | USD | 196 | Activo |
| `151` | CG5712-SERVICIO DE NORMALIZACIÃ³N Y GE | 30 - TECNOLOGIA | 3300286038 | (2025-01-04 al 2025-20-10) | PEN | 196 | Activo |
| `152` | GEOCODIFICACION OCT-25 A MAR-26 | 30 - TECNOLOGIA | 3300298453 | (2025-01-10 al 2026-31-03) | PEN | 196 | Activo |
| `153` | CG476-RENOVACIÃ³N SOPORTE AVANZADO DEBD | 30 - TECNOLOGIA | 3300266608 | (2023-09-11 al 2025-08-11) | PEN | 214 | Activo |
| `154` | CG3084 - SERVICIO DE SOPORTE AVANZADO MI | 30 - TECNOLOGIA | 3300275170 | (2024-01-07 al 2026-30-06) | PEN | 214 | Activo |
| `155` | CG3342 - RENOVACIÃ³N SOPORTE SOLARIS M5 | 30 - TECNOLOGIA | 3300278301 | (2024-01-10 al 2026-30-09) | PEN | 214 | Activo |
| `156` | CG6525-COPIA DE SOPORTE DBA TERADATA | 30 - TECNOLOGIA | 3300293847 | (2025-02-10 al 2026-01-10) | PEN | 214 | Activo |
| `157` | CG6820-SOPORTE AVANZADO DE BASE DE DA | 30 - TECNOLOGIA | 3300298498 | (2025-16-11 al 2026-15-01) | PEN | 214 | Activo |
| `158` | SERVICIO CUSTODIA MEDIO MAGNÃ©TICOS | 30 - TECNOLOGIA | 3300216809 | (2021-01-07 al 2025-30-09) | PEN | 59 | Activo |
| `159` | CG6480-CUSTODIA MEDIOS MAGNETICOS  - | 30 - TECNOLOGIA | 3300296264 | (2025-01-10 al 2025-31-12) | PEN | 59 | Activo |
| `160` | CG7108-COPIA DE NUEVO CONTRATO CUSTOD | 30 - TECNOLOGIA | 3300299983 | (2025-18-12 al 2028-31-12) | PEN | 59 | Activo |
| `161` | CG1162 - UPGRADE SERVICE PACK ALTAMIRA | 30 - TECNOLOGIA | 3300268890 | (2024-01-01 al 2026-31-12) | EUR | 216 | Activo |
| `162` | CG784 - RENOVACIÃ³N SOPORTE ALTAMIRA N1 | 30 - TECNOLOGIA | 3300269746 | (2024-01-01 al 2026-31-12) | PEN | 216 | Activo |
| `163` | CG5824-BOLSA DE JORNADAS ERICSSON PAR | 30 - TECNOLOGIA | 3300293163 | (2025-20-08 al 2025-31-12) | EUR | 216 | Activo |
| `164` | CG3254 - RENOVACIÃ³N SOPORTE CISCO- PLATA | 30 - TECNOLOGIA | 3300276149 | (2024-01-05 al 2025-30-04) | USD | 228 | Activo |
| `165` | CG6036-COPIA DE SOPORTE EQUIPOS CISCO | 30 - TECNOLOGIA | 3300292638 | (2025-01-05 al 2026-30-04) | USD | 228 | Activo |
| `166` | CG4930-OPEX A 30 DIAS: EXTENSIÃ³N CONT | 30 - TECNOLOGIA | 3300283121 | (2025-01-03 al 2025-31-12) | PEN | 1 | Activo |
| `167` | CG5553-RENOVACIÃ³N SOPORTE SWITCHES SA | 30 - TECNOLOGIA | 3300293418 | (2025-10-09 al 2026-09-09) | USD | 242 | Activo |
| `168` | CG1295 - SAPIENSNET SOPORTE | 30 - TECNOLOGIA | 3300270314 | (2024-01-01 al 2025-31-12) | USD | 218 | Activo |
| `169` | HOUSING PROYECTO DAYTONA | 30 - TECNOLOGIA | 3300188783 | (2019-24-07 al 2029-31-12) | PEN | 189 | Activo |
| `170` | CG1654 - RENOVACIÃ³N SOPORTE NOVARÃ¡N | 30 - TECNOLOGIA | 3300273397 | (2024-01-01 al 2026-31-01) | USD | 225 | Activo |
| `171` | SERVICIO  : SOPORTE DBA TERADATA DWH / | 30 - TECNOLOGIA | 3300271759 | (2024-01-03 al 2025-30-09) | PEN | 222 | Activo |
| `172` | SERVICIO UNIFICADO SERVICE DESK/WORKPLAC | 30 - TECNOLOGIA | 3300249709 | (2022-01-10 al 2025-30-06) | PEN | 202 | Activo |
| `173` | CL CANAL PREFERENTE NOV23 A DIC24 | 30 - TECNOLOGIA | 3300269540 | (2023-01-11 al 2025-15-05) | PEN | 202 | Activo |
| `174` | CG3262 - SERVICIO WORKPLACE - NUEVO CM | 30 - TECNOLOGIA | 3300283289 | (2025-01-07 al 2028-30-06) | PEN | 202 | Activo |
| `175` | CG3781 - RENOVACIÃ³N SOPORTE SIROPE | 30 - TECNOLOGIA | 3300281844 | (2025-01-01 al 2025-31-12) | USD | 234 | Activo |
| `176` | CG2214 - SMSC USSD ANTISPAM HACOM PER | 30 - TECNOLOGIA | 3300273812 | (2024-01-07 al 2027-30-06) | USD | 226 | Activo |
| `177` | CG3783 - SOPORTE CEBRA SISMATE | 30 - TECNOLOGIA | 3300280705 | (2024-01-12 al 2026-30-11) | USD | 226 | Activo |
| `178` | CG6653-COPIA DE SERVICIOS SMSC - HACO | 30 - TECNOLOGIA | 3300298414 | (2026-01-01 al 2026-31-12) | USD | 226 | Activo |
| `179` | CG6652-SERVICIOS SMSC - HACOM - 2025 | 30 - TECNOLOGIA | 3300298415 | (2025-01-08 al 2025-31-12) | USD | 226 | Activo |
| `180` | RENTING NUEVOS EQUIPOS | 30 - TECNOLOGIA | 3300207630 | (2020-02-11 al 2023-31-12) | USD | 190 | Activo |
| `181` | CG4535-COPIA DE SOPORTE HUAWEI PLATAF | 30 - TECNOLOGIA | 3300284559 | (2025-01-01 al 2025-31-12) | USD | 9 | Activo |
| `182` | SETUP PROYECTO MATRIX-CONTACT CENTER | 30 - TECNOLOGIA | 3300285861 | (2025-01-05 al 2028-30-06) | USD | 9 | Activo |
| `183` | CG5676-DISCOS PARA PROYECTO RT STORAG | 30 - TECNOLOGIA | 3300292781 | (2025-17-07 al 2028-25-12) | USD | 9 | Activo |
| `184` | CG1633 - RENOVACIÃ³N ELA 2024-2026 | 30 - TECNOLOGIA | 3300268481 | (2023-28-12 al 2026-31-12) | USD | 215 | Activo |
| `185` | SERVICIO UNIFICADO TI - APLICACIONES (AM | 30 - TECNOLOGIA | 3300216773 | (2021-01-04 al 2024-30-11) | PEN | 24 | Activo |
| `186` | JUL-23 A JUN-26 BLOQUE III - GESTIÃ³N P3 | 30 - TECNOLOGIA | 3300265545 | (2023-01-07 al 2026-30-06) | PEN | 24 | Activo |
| `187` | CG733 - SERVICIO DESARROLLOS RPA 2024-26 | 30 - TECNOLOGIA | 3300269738 | (2024-01-01 al 2026-31-12) | PEN | 24 | Activo |
| `188` | CG2634 - RENOVACIÃ³N SOPORTE AGENDADOR N3 | 30 - TECNOLOGIA | 3300276127 | (2024-01-08 al 2026-31-07) | PEN | 24 | Activo |
| `189` | CG3290 - AM LEGADOS 2024-2026  BLOQUE 1 | 30 - TECNOLOGIA | 3300277800 | (2024-01-10 al 2026-30-06) | PEN | 24 | Activo |
| `190` | CG4261 - SOPORTE FUNCIONAL N1 Y MONITORE | 30 - TECNOLOGIA | 3300281268 | (2025-01-04 al 2028-31-03) | PEN | 24 | Activo |
| `191` | CG3864 - CM MULTIANUALES DE TESTING | 30 - TECNOLOGIA | 3300285955 | (2025-01-08 al 2028-31-07) | PEN | 241 | Activo |
| `192` | MANTENIMIENTO LICENCIAS CSG | 30 - TECNOLOGIA | 3300254026 | (2023-01-01 al 2025-31-12) | USD | 206 | Activo |
| `193` | SUSCRIPCIÃ³N E2VAULT | 30 - TECNOLOGIA | 3300242419 | (2022-01-07 al 2025-30-06) | USD | 199 | Activo |
| `194` | CG3074 - HPEXSTREAM - WIC- SISFIN- E2VAU | 30 - TECNOLOGIA | 3300280189 | (2024-28-11 al 2027-31-10) | PEN | 199 | Activo |
| `195` | CG5905-RENOVACIÃ³N SOPORTE DE LICENCIA | 30 - TECNOLOGIA | 3300292555 | (2025-01-07 al 2028-30-06) | USD | 199 | Activo |
| `196` | CG3442 - RENOVACIÃ³N SOPORTE Y MANTENIMIE | 30 - TECNOLOGIA | 3300278826 | (2024-01-10 al 2027-31-08) | PEN | 231 | Activo |
| `197` | SERVICIOS DE IMPRESIÃ³N 2023 -2026 | 30 - TECNOLOGIA | 3300255555 | (2023-01-07 al 2026-30-06) | USD | 207 | Activo |
| `198` | CG3614 - RENOVACIÃ³N ASISTENCIA TÃ©CNICA S | 30 - TECNOLOGIA | 3300282125 | (2025-01-01 al 2026-31-12) | USD | 235 | Activo |
| `199` | RENOVACIÃ³N REDHAT SISTEMAS TI | 30 - TECNOLOGIA | 3300251161 | (2022-23-12 al 2026-31-12) | USD | 203 | Activo |
| `200` | CG1633 - RENOVACIÃ³N ELA 2024-2026 | 30 - TECNOLOGIA | 3300268480 | (2023-28-12 al 2026-31-12) | USD | 203 | Activo |
| `201` | CG2333 - CONSOLIDACIÃ³N PEDIDOS ACTIVADOR | 30 - TECNOLOGIA | 3300274623 | (2024-29-05 al 2025-31-12) | USD | 18 | Activo |
| `202` | CG3659 - SOPORTE ACS 2025 | 30 - TECNOLOGIA | 3300281864 | (2025-01-01 al 2025-31-12) | USD | 18 | Activo |
| `203` | B2B_SF_SOP Y MANT MENSUAL 2022 - 2025 | 30 - TECNOLOGIA | 3300236398 | (2022-01-02 al 2025-28-02) | PEN | 195 | Activo |
| `204` | CG6108-SOPORTE Y MANTENIMIENTO PLATAF | 30 - TECNOLOGIA | 3300293155 | (2025-01-09 al 2026-31-03) | PEN | 195 | Activo |
| `205` | CG6136-SOPORTE Y MANTENIMIENTO PLATAF | 30 - TECNOLOGIA | 3300293156 | (2025-01-04 al 2025-31-08) | PEN | 195 | Activo |
| `206` | SERVICIO UNIFICADO TI - INFRAESTRUCTURA, | 30 - TECNOLOGIA | 3300216774 | (2021-01-04 al 2025-30-08) | PEN | 192 | Activo |
| `207` | AM BLOQUE2  SISTEMAS CANALES DE ATENCIÃ³N | 30 - TECNOLOGIA | 3300266340 | (2023-01-07 al 2026-30-06) | PEN | 192 | Activo |
| `208` | TP295208 16.05.2024 22:20 | 30 - TECNOLOGIA | 3300278291 | (2024-02-10 al 2026-01-10) | PEN | 192 | Activo |
| `209` | CG6008-AMPLIACIÃ³N PROJECT ONE | 30 - TECNOLOGIA | 3300293419 | (2025-01-08 al 2026-31-01) | PEN | 192 | Activo |
| `210` | CG2967 - SERVICIO ESPECIALIZADO TI STAR | 30 - TECNOLOGIA | 3300277057 | (2024-01-07 al 2025-30-06) | PEN | 229 | Activo |
| `211` | CG5548-SERVICIO ESPECIALIZADO TI STAR | 30 - TECNOLOGIA | 3300293238 | (2025-01-07 al 2026-30-06) | PEN | 229 | Activo |
| `212` | CG6184-RENOVACIÃ³N SOPORTE STORAGE HP | 30 - TECNOLOGIA | 3300293601 | (2025-01-10 al 2026-30-09) | USD | 243 | Activo |
| `213` | FEAT-7738 UPGRADE BD COLECTORA | 30 - TECNOLOGIA | 3300252405 | (2023-08-02 al 2026-07-02) | USD | 205 | Activo |
| `214` | SOPORTE MULTIVENDOR JUL2022 A JUN2025 | 30 - TECNOLOGIA | 3300241117 | (2022-01-07 al 2025-30-06) | USD | 197 | Activo |
| `215` | CG3344 - RENOVACIÃ³N DE SOPORTE STORAGE H | 30 - TECNOLOGIA | 3300278295 | (2024-30-09 al 2025-29-09) | USD | 197 | Activo |
| `216` | CG5845-RENOVACION SOPORTE MULTIVENDOR | 30 - TECNOLOGIA | 3300292812 | (2025-01-07 al 2026-30-06) | USD | 197 | Activo |
| `217` | CG6495- TRASLADO DE EQUIPOS WORKPLACE | 30 - TECNOLOGIA | 3300297913 | (2025-01-10 al 2025-31-12) | PEN | 245 | Activo |
| `218` | SOPORTE GEOLOCALIZACIÃ³N | 30 - TECNOLOGIA | 3300264924 | (2023-01-07 al 2026-30-06) | USD | 212 | Activo |
| `219` | CG6420 - RENOVACIÃ³N SOPORTE VMS DIC 2024 | 30 - TECNOLOGIA | 3300296570 | (2024-01-12 al 2025-31-12) | USD | 244 | Activo |
| `220` | SERVICIO  : RENOVACIÃ³N SOPORTE PLATAFOR | 30 - TECNOLOGIA | 3300270572 | (2024-01-02 al 2025-31-01) | USD | 219 | Activo |
| `221` | CG4913-NUEVA CESTA - RENOVACIÃ³N SOPOR | 30 - TECNOLOGIA | 3300283385 | (2025-01-02 al 2026-31-01) | USD | 219 | Activo |
| `222` | CG6039-NUEVA CESTA - SOPORTE PLATAFOR | 30 - TECNOLOGIA | 3300293405 | (2025-01-08 al 2026-30-09) | USD | 219 | Activo |
| `223` | CG2644 - RENOVACIÃ³N SOPORTE MENSAJERIA C | 30 - TECNOLOGIA | 3300273245 | (2024-01-04 al 2025-31-03) | USD | 224 | Activo |
| `224` | CG5388-RENOVACIÃ³N SOPORTE MENSAJERÃ­A | 30 - TECNOLOGIA | 3300288029 | (2025-01-04 al 2026-31-03) | USD | 224 | Activo |
| `225` | CERTIFICADOS DIGITALES | 30 - TECNOLOGIA | 3300236317 | (2022-01-01 al 2025-31-03) | USD | 194 | Activo |
| `226` | CG3847 - CERTIFICADOS DIGITALES Y FACTUR | 30 - TECNOLOGIA | 3300281418 | (2025-01-04 al 2027-31-12) | USD | 194 | Activo |
| `227` | ADJUDICACIÃ³N: LICENCIAS THINKCELL 2025 ( | 30 - TECNOLOGIA | 3300283858 | (2025-25-03 al 2025-31-12) | USD | 239 | Activo |
| `228` | CG1924 - PERFILES DIGITALES | 30 - TECNOLOGIA | 3300270672 | (2024-22-01 al 2025-31-01) | USD | 220 | Activo |
| `229` | AMPLIACIÃ³N DE SUSCRIPCIÃ³N MICROSOFT AZUR | 30 - TECNOLOGIA | 3300215791 | (2021-01-04 al 2025-31-12) | USD | 191 | Activo |
| `230` | CG1879 - LICENCIAS MICROSOFT PER | 30 - TECNOLOGIA | 3300272390 | (2024-27-03 al 2027-31-03) | USD | 191 | Activo |
| `231` | CG3720 - NUEVO CM CONSUMOS HUAWEI CLOUD | 30 - TECNOLOGIA | 3300280990 | (2024-23-12 al 2027-31-12) | USD | 233 | Activo |
| `232` | CG4279- SOPORTE HFC-BP 2025 | 30 - TECNOLOGIA | 3300282876 | (2025-01-01 al 2025-31-12) | USD | 237 | Activo |
| `233` | AM BLOQUE 1 CANALES DIGITALES E CARE - E | 30 - TECNOLOGIA | 3300265546 | (2023-01-08 al 2026-30-06) | PEN | 213 | Activo |
| `234` | SERVICIO SOPORTE HERRAMIENTAS MONITOREO | 30 - TECNOLOGIA | 3300261288 | (2023-01-07 al 2025-30-06) | PEN | 209 | Activo |
| `235` | CG3150 - SUSCRIPCIONES DISCOVERY | 30 - TECNOLOGIA | 3300275620 | (2024-01-07 al 2025-31-12) | USD | 209 | Activo |
| `236` | CG3268 - HERRAMIENTA DE MONITOREO & OBSE | 30 - TECNOLOGIA | 3300277089 | (2024-19-08 al 2027-18-08) | USD | 209 | Activo |
| `237` | CG2247 - PROYECTO DISCOVERY - SERVICIOS | 30 - TECNOLOGIA | 3300278292 | (2024-01-10 al 2025-31-12) | PEN | 209 | Activo |
| `238` | CG1307 - SOPORTE Y MANTENIMIENTO EASYWIN | 30 - TECNOLOGIA | 3300271749 | (2024-01-01 al 2025-31-12) | PEN | 221 | Activo |
| `239` | CG3782 - RENOVACIÃ³N SOPORTE APPOLO | 30 - TECNOLOGIA | 3300283707 | (2025-01-01 al 2025-31-12) | PEN | 238 | Activo |
| `240` | SERVICIO DE SOPORTE APLICACIONES BYTE | 30 - TECNOLOGIA | 3300242306 | (2022-01-05 al 2025-30-04) | PEN | 198 | Activo |
| `241` | CG1168 - MEDIADOR DE PAGOS - SOPORTE | 30 - TECNOLOGIA | 3300273951 | (2024-01-05 al 2025-31-07) | USD | 198 | Activo |
| `242` | CG4863-SOPORTE DE APLICACIONES  TBS 2 | 30 - TECNOLOGIA | 3300285812 | (2025-01-05 al 2028-30-04) | PEN | 198 | Activo |
| `243` | B2B_DD_CONTRATO MARCO SERVICIOS GESTIONA | 30 - TECNOLOGIA | 3300252028 | (2023-01-01 al 2025-31-12) | USD | 204 | Activo |
| `244` | CG2996 - DESARROLLOS EVOLUTIVOS MATRIX | 30 - TECNOLOGIA | 3300281570 | (2024-03-09 al 2026-31-12) | USD | 204 | Activo |
| `245` | RENOVACIÃ³N LIFERAY | 30 - TECNOLOGIA | 3300218497 | (2021-24-05 al 2025-30-04) | USD | 193 | Activo |
| `246` | B2B_AH_CONTRATO JAGUAR | 30 - TECNOLOGIA | 3300244746 | (2022-01-05 al 2026-31-07) | PEN | 201 | Activo |
| `247` | NUEVA ADJ. SERVICIO DE CATERING | 30 - TECNOLOGIA | 3300261236 | (2023-01-07 al 2026-30-06) | PEN | 208 | Activo |
| `248` | CG431- SERVICIO DE HUELLERO (PLATAFORMA) | 30 - TECNOLOGIA | 3300262183 | (2023-01-07 al 2026-30-06) | PEN | 210 | Activo |
| `249` | PLANIFICACION Y CALIDAD DE REDES | 17 - CORE IP | 3300293425 | (09-09-25 al 30-12-27) | USD | 29 | Activo |
| `250` | PLANIFICACION Y CALIDAD DE REDES | 17 - CORE IP | 3300293425 | (06-11-25 al 30-12-27) | USD | 9 | Inactivo |
| `251` | PLANIFICACION Y CALIDAD DE REDES | 17 - CORE IP | 3300293423 | (06-11-25 al 30-12-27) | USD | 9 | Activo |
| `252` | CONTRATO BUCLE | 31 - STC | 3300283123 | (31-08-25 al 27-02-27) | PEN | 1 | Inactivo |
| `253` | CONTRATO BUCLE | 31 - STC | 3300283130 | (31-08-25 al 27-02-27) | PEN | 10 | Inactivo |
| `254` | CONTRATO BUCLE | 31 - STC | 3300283129 | (31-08-25 al 27-02-27) | PEN | 3 | Inactivo |
| `255` | CONTRATO BUCLE | 31 - STC | 3300283128 | (31-08-25 al 27-02-27) | PEN | 2 | Activo |
| `256` | CONTRATO BUCLE | 31 - STC | 3300283127 | (31-08-25 al 27-02-27) | PEN | 11 | Activo |
| `257` | IP FUSION 25-27 PERUÂ  | 30 - TECNOLOGIA | 3300293425 | (09-09-25 al 30-12-27) | USD | 29 | Activo |
| `258` | IP FUSION 25-27 PERUÂ  | 30 - TECNOLOGIA | 3300293423 | (09-09-25 al 30-12-27) | USD | 9 | Inactivo |
| `259` | TRANSPORTE | 16 - TRANSPORTE | 3300293474 | (11-09-25 al 30-12-26) | USD | 9 | Activo |
| `260` | ALQ.ESPACIOS | 30 - TECNOLOGIA | 3300019985 | (2012-27-08 al 2029-30-05) | PEN | 246 | Activo |
| `261` | ALQ.ESPACIOS PARA COUBICACIONES | 30 - TECNOLOGIA | 3300095960 | (2015-13-08 al 2031-30-11) | PEN | 247 | Activo |
| `262` | ALQ.ESPACIOS PARA COUBICACIONES | 30 - TECNOLOGIA | 3300096760 | (2015-13-08 al 2031-30-11) | PEN | 248 | Activo |
| `263` | ALQUIL.ESPAC.Ã‰ INFRAESTRUCT.DE TORREROS | 30 - TECNOLOGIA | 3300122474 | (2016-15-12 al 2027-30-12) | PEN | 249 | Activo |
| `264` | ALQUILER DE ESPACIO E INFRAESTRUCTURA DE | 30 - TECNOLOGIA | 3300157091 | (2018-01-08 al 2029-30-11) | PEN | 250 | Activo |
| `265` | ALQ ESPACIOS EN TORRES (ESP ADIC) | 30 - TECNOLOGIA | 3300166545 | (2018-01-08 al 2030-31-12) | PEN | 250 | Activo |
| `266` | ALQUILER DE ESPACIO E INFRAESTRUCTUDA DE | 30 - TECNOLOGIA | 3300179765 | (2019-31-01 al 2029-30-05) | PEN | 251 | Activo |
| `267` | FORMALIZACIÃ“N CESIONES TORREROS | 30 - TECNOLOGIA | 3300196566 | (2020-01-02 al 2029-31-08) | PEN | 252 | Activo |
| `268` | ALQUILER DE ESPACIO E INFRAESTRUCTURA | 30 - TECNOLOGIA | 3300200593 | (2020-01-06 al 2029-30-06) | PEN | 253 | Activo |
| `269` | ALQUILER DE ESPACIO E INFRAESTRUCTURA | 30 - TECNOLOGIA | 3300200665 | (2020-01-06 al 2029-30-06) | PEN | 53 | Activo |
| `270` | AMPLIACIÃ“N ALQUILER TORRERO | 30 - TECNOLOGIA | 3300201587 | (2020-17-07 al 2034-31-07) | PEN | 248 | Activo |
| `271` | AMPLIACIÃ“N ALQUILER TORRERO | 30 - TECNOLOGIA | 3300201588 | (2020-17-07 al 2030-31-07) | PEN | 247 | Activo |
| `272` | FORMALIZACIÃ“N CESIONES TORREROS | 30 - TECNOLOGIA | 3300204147 | (2020-01-07 al 2030-31-07) | PEN | 250 | Activo |
| `273` | ALQUILER DE ESPACIO E INFRAESTRUCTURA  D | 30 - TECNOLOGIA | 3300204786 | (2020-01-05 al 2029-30-12) | PEN | 254 | Activo |
| `274` | CESIÃ“N  DE INFRATEL A INFRATEL TOWERS | 30 - TECNOLOGIA | 3300213656 | (2021-04-02 al 2029-31-12) | PEN | 255 | Activo |
| `275` | CESIÃ“N  DE INFRATEL A INFRATEL TOWERS | 30 - TECNOLOGIA | 3300232203 | (2021-04-02 al 2029-31-12) | PEN | 252 | Activo |
| `276` | ALQU.DE ESPAC.E INFRAESTR.DE TORREROS-DT | 30 - TECNOLOGIA | 3300232489 | (2022-01-01 al 2029-31-12) | PEN | 252 | Activo |
| `277` | ALQUILER DE ESPACIO E INFRAESTRUCTURA | 30 - TECNOLOGIA | 3300238549 | (2020-01-06 al 2029-30-06) | PEN | 252 | Activo |
| `278` | ALQUILER DE ESPACIO E INFRAESTRUCTURA  D | 30 - TECNOLOGIA | 3300241370 | (2020-01-05 al 2029-30-12) | PEN | 250 | Activo |
| `279` | ALQUILER DE ESPACIO E INFRAESTRUCTURA D | 30 - TECNOLOGIA | 3300242776 | (2022-01-01 al 2031-31-12) | PEN | 252 | Activo |
| `280` | ALQUILER DE ESPACIO E INFRAESTRUCTURABT | 30 - TECNOLOGIA | 3300244694 | (2022-01-05 al 2031-31-10) | PEN | 250 | Activo |
| `281` | USUFRUCTO CON ATC CHACARILLA Y YANAHUARA | 30 - TECNOLOGIA | 3300252142 | (2023-01-01 al 2032-31-12) | PEN | 250 | Activo |
| `282` | ALQUILER DE ESPACIO E INFRAESTRUCTURA | 30 - TECNOLOGIA | 3300252421 | (2023-01-01 al 2027-30-09) | PEN | 246 | Activo |
| `283` | ALQUILER DE RENTA BTS  COLO | 30 - TECNOLOGIA | 3300253631 | (2023-15-03 al 2033-31-12) | PEN | 246 | Activo |
| `284` | ALQUILER TORRERO - CESION BTS A ATP | 30 - TECNOLOGIA | 3300253696 | (2023-01-01 al 2028-31-12) | PEN | 246 | Activo |
| `285` | ALQUILER DE RENTA BTS  COLO | 30 - TECNOLOGIA | 3300265334 | (2023-15-03 al 2033-31-12) | PEN | 256 | Activo |
| `286` | ALQUILER DE RENTA BTS  COLO | 30 - TECNOLOGIA | 3300265335 | (2023-15-03 al 2033-31-12) | PEN | 257 | Activo |
| `287` | CG595 -ALTAS PLAN DE OBRAS | 30 - TECNOLOGIA | 3300267980 | (2023-05-12 al 2033-31-12) | PEN | 250 | Activo |
| `288` | CG1298 - CESIÃ“N DE ALQUILER DE TORRES | 30 - TECNOLOGIA | 3300268496 | (2023-22-12 al 2025-31-12) | PEN | 252 | Activo |
| `289` | CG1488 - ALQUILER DE TORRES ATC - VENTA | 30 - TECNOLOGIA | 3300270604 | (2023-01-12 al 2030-31-12) | PEN | 250 | Activo |
| `290` | CG928 - CESIÃ“N DE ALQUILER DE TORRES | 30 - TECNOLOGIA | 3300272069 | (2023-01-10 al 2030-30-09) | PEN | 252 | Activo |
| `291` | CG2738 - CONTRATO COLLO CON LA EMPRESA S | 30 - TECNOLOGIA | 3300276300 | (2024-01-01 al 2028-31-12) | PEN | 258 | Activo |
| `292` | CG3346 - PROYECTO ALBA (ATC) - ESTACIONE | 30 - TECNOLOGIA | 3300277719 | (2024-01-01 al 2028-31-12) | PEN | 250 | Activo |
| `293` | CG3343 - READJUDICACIÃ“N DEL PLAN DE OBRA | 30 - TECNOLOGIA | 3300278230 | (2024-01-09 al 2034-31-08) | PEN | 53 | Activo |
| `294` | CG3343 - READJUDICACIÃ“N DEL PLAN DE OBRA | 30 - TECNOLOGIA | 3300278231 | (2024-01-09 al 2034-31-08) | PEN | 246 | Activo |
| `295` | CG3343 - READJUDICACIÃ“N DEL PLAN DE OBRA | 30 - TECNOLOGIA | 3300278232 | (2024-01-09 al 2034-31-08) | PEN | 45 | Activo |
| `296` | CG3343 - READJUDICACIÃ“N DEL PLAN DE OBRA | 30 - TECNOLOGIA | 3300278243 | (2024-01-09 al 2034-31-08) | PEN | 256 | Activo |
| `297` | CG3343 - READJUDICACIÃ“N DEL PLAN DE OBRA | 30 - TECNOLOGIA | 3300278244 | (2024-01-09 al 2034-31-08) | PEN | 257 | Activo |
| `298` | CG3343 - READJUDICACIÃ“N DEL PLAN DE OBRA | 30 - TECNOLOGIA | 3300278246 | (2024-01-09 al 2034-31-08) | PEN | 250 | Activo |
| `299` | CG2845 - CESTA ATC REEMPLAZO | 30 - TECNOLOGIA | 3300278873 | (2024-01-09 al 2029-30-05) | PEN | 250 | Activo |
| `300` | CG4715-REEMPLAZO CM 3300095959 SBA | 30 - TECNOLOGIA | 3300283089 | (2025-01-01 al 2029-31-12) | PEN | 259 | Activo |
| `301` | CG3927 - PROYECTO DAS - TERMINAL 2 - AER | 30 - TECNOLOGIA | 3300288071 | (2025-01-01 al 2035-31-12) | USD | 260 | Activo |
| `302` | CG5521-RENOVACIÃ“N 187 TORRES TBS | 30 - TECNOLOGIA | 3300291393 | (2025-01-01 al 2030-31-07) | PEN | 248 | Activo |
| `303` | CG5930-RENOVACIÃ“N 24 SITIOS ATP (FIN2 | 30 - TECNOLOGIA | 3300292562 | (2025-01-06 al 2030-30-06) | PEN | 246 | Activo |
| `304` | CG5518-RENOVACIÃ“N 112 TORRES SBA | 30 - TECNOLOGIA | 3300293004 | (2025-01-06 al 2033-31-12) | PEN | 259 | Activo |
| `305` | CG7004-ATC  MLA 2025-2035 RENTA TORRE | 30 - TECNOLOGIA | 3300299138 | (2025-01-12 al 2035-31-12) | PEN | 250 | Activo |
| `306` | CG7006-ATC MLA 2025-2035 RENTA SITIO | 30 - TECNOLOGIA | 3300299139 | (2025-01-12 al 2035-31-12) | USD | 250 | Activo |
| `307` | CG7005-ATC MLA 2025-2035  RENTA SITIO | 30 - TECNOLOGIA | 3300299140 | (2025-01-12 al 2035-31-12) | PEN | 250 | Activo |
| `308` | SERV ICIOS Y SUMINISTROS | 15 - REN - SUM Y SERV | 3300301733 | (12-02-26 al 30-12-26) | USD | 23 | Activo |
| `309` | BANDA KA 3600 MHZ | 30 - TECNOLOGIA | 3300088813 | (2014-31-12 al 2030-31-12) | USD | 262 | Activo |
| `310` | SOPORTE NOKIA (REWRAPPER / FCC Y RET) | 30 - TECNOLOGIA | 3300252236 | (2023-30-01 al 2026-31-10) | USD | 203 | Activo |
| `311` | SEGURIDAD | 30 - TECNOLOGIA | 3300260660 | (2023-01-07 al 2026-30-06) | PEN | 64 | Activo |
| `312` | PROYECTO SATELITAL LURIN FASE 2 | 30 - TECNOLOGIA | 3300261068 | (2023-01-07 al 2026-31-12) | USD | 272 | Activo |
| `313` | FLM COMFICA | 30 - TECNOLOGIA | 3300270145 | (2024-01-03 al 2027-28-02) | PEN | 10 | Inactivo |
| `314` | FLM HUAWEI | 30 - TECNOLOGIA | 3300270146 | (2024-01-03 al 2027-28-02) | PEN | 9 | Inactivo |
| `315` | ENERGÃ­A ELÃ©CTRICA RED FIJA | 30 - TECNOLOGIA | 3300274370 | (2024-01-07 al 2029-30-06) | PEN | 263 | Activo |
| `316` | SOP. RED EMPRESARIAL SIGMARS | 30 - TECNOLOGIA | 3300276131 | (2024-01-05 al 2026-30-04) | PEN | 264 | Activo |
| `317` | CANDADOS ELECTRÃ³NICOS | 30 - TECNOLOGIA | 3300278808 | (2024-01-06 al 2026-31-05) | PEN | 265 | Activo |
| `318` | MONETIZACIÃ³N DE COBRE / DESMONTAJE DEL PROY. COBRE | 30 - TECNOLOGIA | 3300281203 | (2025-06-01 al 2027-31-01) | PEN | 266 | Activo |
| `319` | SERVICIOS DE PROCESAMIENTO DE DATOS SATELITAL BANDA KA | 30 - TECNOLOGIA | 3300281626 | (2025-22-01 al 2028-31-01) | PEN | 272 | Activo |
| `320` | PAGO SERVICIOS APAGADO PLANTA EXTERNA  RED CMTS | 30 - TECNOLOGIA | 3300283123 | (2025-01-09 al 2027-28-02) | PEN | 1 | Activo |
| `321` | SERVICIOS DE APAGADOS | 30 - TECNOLOGIA | 3300283129 | (2025-01-09 al 2027-28-02) | PEN | 3 | Activo |
| `322` | APAGADO DE RED HFC TECNOLOGÃ­A 5 CMTS CASA Y 3 CMTS CISCO | 30 - TECNOLOGIA | 3300283130 | (2025-01-09 al 2027-28-02) | PEN | 10 | Activo |
| `323` | Mantenimiento Plataforma RF | 30 - TECNOLOGIA | 3300284279 | (2025-04-04 al 2027-04-03) | PEN | 267 | Activo |
| `324` | RAN SUPPORT | 30 - TECNOLOGIA | 3300284411 | (2025-01-01 al 2027-31-12) | USD | 9 | Activo |
| `325` | SUPPORT SERVICE | 30 - TECNOLOGIA | 3300284679 | (2025-01-01 al 2027-31-12) | USD | 9 | Activo |
| `326` | SUPPORT SERVICE FOR DATACOMM NETWORK | 30 - TECNOLOGIA | 3300292639 | (2025-01-01 al 2026-30-04) | USD | 9 | Activo |
| `327` | RED DE AGREGADORES JUNIPER | 30 - TECNOLOGIA | 3300292640 | (2024-01-05 al 2026-30-04) | USD | 268 | Activo |
| `328` | Soporte NOKIA IPTV 7750 |  | 3300292641 | (2025-05-01 al 2026-04-30) | USD | 18 | Activo |
| `329` | SOPORTE HARDWARE | 30 - TECNOLOGIA | 3300292812 | (2025-01-07 al 2026-30-06) | USD | 197 | Inactivo |
| `330` | MNTTO RED DE TRANSPORTE YUR-IQU | 30 - TECNOLOGIA | 3300293732 | (2024-01-05 al 2026-18-08) | PEN | 269 | Activo |
| `331` | SOPORTE HARDWARE | 30 - TECNOLOGIA | 3300298338 | (2025-11-11 al 2027-10-11) | PEN | 264 | Activo |
| `332` | Soporte NOKIA IPTV 7750 |  | 3300298816 | (2025-01-01 al 2026-12-31) | USD | 235 | Activo |
| `333` | SOP. Y ASISTENCIA TÃ‰CNICA EN MANTTO. DE STP TEKELEC | 30 - TECNOLOGIA | 3300299154 | (2025-22-12 al 2026-21-12) | USD | 270 | Activo |
| `334` | SOPORTE Y LICENCIAS | 30 - TECNOLOGIA | 3300299957 | (2025-19-12 al 2026-18-12) | USD | 271 | Activo |
| `335` | LicitaciÃ³n NOC de Red (Contrato UNM) |  | 3300300221 | (2026-02-01 al 2029-01-31) | USD | 9 | Activo |
| `336` | SISTEMA DE MONITOREO VIDEOWALL | 30 - TECNOLOGIA | 3300299877 | (14-01-26 al 30-12-27) | PEN | 274 | Activo |
| `337` | LICENCIAS SERVERS WINDOWS RED IPTV | 30 - TECNOLOGIA | 3300275708 | (06-08-24 al 30-03-27) | USD | 191 | Activo |
| `338` | SOPORTE F5-RED IPTV | 30 - TECNOLOGIA | 3300278037 | (07-06-24 al 30-05-26) | USD | 275 | Activo |
| `339` | SOPORTE FW FORTINET-RED IPTV | 30 - TECNOLOGIA | 3300277757 | (31-05-24 al 30-05-26) | USD | 276 | Activo |
| `340` | TORRES AJ-3300302933-SBE 2026 | 1 - SBE | 3300302933 | (01-03-26 al 30-09-26) | PEN | 46 | Activo |
| `341` | CENS-3300302932-SBE 2026 | 1 - SBE | 3300302932 | (01-03-26 al 30-09-26) | PEN | 45 | Activo |
| `342` | SETELSAT-3300302934-SBE 2026 | 1 - SBE | 3300302934 | (01-03-26 al 30-09-26) | PEN | 50 | Activo |
| `343` | CENS-3300302955-SBE 2026 | 1 - SBE | 3300302955 | (01-03-26 al 30-09-26) | PEN | 45 | Activo |
| `344` | TECHTRONIC-3300302939-SBE 2026 | 1 - SBE | 3300302939 | (01-03-26 al 30-09-26) | PEN | 273 | Activo |
| `345` | SERVICIO DE CELULARES SATELITALES | 30 - TECNOLOGIA | SJ2021TPERU3482 | (31-12-25 al 30-12-27) | USD | 277 | Activo |
| `346` | SOPORTE NAGRA IPTV (SOFTWARE) | 30 - TECNOLOGIA | 3300292641 | (30-04-25 al 03-03-26) | USD | 18 | Activo |
| `347` | LICENCIAS POR DISPOSITIVOS | 30 - TECNOLOGIA | 3300298816 | (31-12-24 al 30-12-26) | USD | 235 | Activo |
| `348` | LICITACIÃ³N NOC DE RED (CONTRATO UNM) | 30 - TECNOLOGIA | 3300300221 | (31-01-26 al 30-01-29) | USD | 9 | Activo |
| `349` | CG6131-SOPORTE SPMRL MULTIVENDOR 2025 | 30 - TECNOLOGIA | 3300297866 | (26-10-25 al 25-10-27) | USD | 278 | Activo |
| `350` | WEPLAN ANALYTICS (PLATAFORMA DE CROWDSOURCING) | 30 - TECNOLOGIA | 4791202415 | (01-03-26 al 28-02-26) | USD | 279 | Activo |
| `351` | FULL STACK - MANTENIMIENTO SISTEMA ONBASE | 30 - TECNOLOGIA | 3300301167 | (2026-01-01 al 2027-31-12) | USD | 223 | Activo |
| `352` | SOPORTE APLICACIÃ³N ONBASE SERV. FIJO | 30 - TECNOLOGIA | 3300301166 | (2026-01-01 al 2027-31-12) | PEN | 223 | Activo |
| `353` | MANT. LICENCIAS MONEYMAP - PLATAFORMA CYVIDIA | 30 - TECNOLOGIA | 4791186662 | (2024-01-01 al 2026-31-12) | USD | 280 | Activo |
| `354` | UMO MANTTO LICENCIAS SYNCSORT 2023-2026 | 30 - TECNOLOGIA | 4791176497 | (2023-01-05 al 2026-30-06) | USD | 200 | Activo |
| `355` | SW 3EROS COMPLEMENTO | 30 - TECNOLOGIA | 4791188661 | (2024-01-10 al 2027-31-12) | USD | 230 | Activo |
| `356` | SOPORTE SSRA | 30 - TECNOLOGIA | 4791200096 | (2026-01-01 al 2027-31-12) | PEN | 281 | Activo |
| `357` | LICENCIAS DE GOOGLE | 30 - TECNOLOGIA | 3300300656 | (2026-18-01 al 2028-31-01) | USD | 196 | Activo |
| `358` | SOPORTE DBA (SOPORTE AVANZADO ORACLE) DEL 16.01.26 AL 15.02.2026 | 30 - TECNOLOGIA | 3300300127 | (2026-16-01 al 2026-15-11) | PEN | 214 | Activo |
| `359` | SOPORTE MEDIDOR DE VELOCIDAD | 30 - TECNOLOGIA | 4791200407 | (2026-01-01 al 2027-31-12) | USD | 282 | Activo |
| `360` | LICENCIAS, SOPORTE Y MANTENIMIENTO 2LBS | 30 - TECNOLOGIA | 4791191556 | (2025-01-01 al 2027-31-12) | USD | 283 | Activo |
| `361` | SERVICIOS DE SOPORTE DEL CPQD PLANT MANAGEMENT (MENSUAL) | 30 - TECNOLOGIA | 3300300067 | (2026-01-01 al 2026-31-12) | USD | 284 | Activo |
| `362` | SOPORTE Y MANTENIMIENTO SAPIENSNET | 30 - TECNOLOGIA | 3300300503 | (2026-01-01 al 2026-31-12) | USD | 218 | Activo |
| `363` | SOPORTE CONSOLIDADOR DE MENSAJERIA | 30 - TECNOLOGIA | 4791187195 | (2024-01-09 al 2026-31-08) | USD | 285 | Activo |
| `364` | SOPORTE FUNCIONAL Y OPERAC. MONEYMAP | 30 - TECNOLOGIA | 4791182149 | (2024-01-01 al 2026-31-10) | PEN | 286 | Activo |
| `365` | SOPORTE N3 DATA STAGE 27.01.26 AL 26.02.26 | 30 - TECNOLOGIA | 4791198679 | (2026-01-10 al 2026-30-09) | USD | 222 | Activo |
| `366` | SOPORTE DATAPOWER DEL 2026 | 30 - TECNOLOGIA | 4791200347 | (2026-01-01 al 2026-31-12) | USD | 222 | Activo |
| `367` | SUSCRIPCIÃ³N GARTNER | 30 - TECNOLOGIA | 4791201977 | (2026-01-03 al 2027-28-02) | USD | 287 | Activo |
| `368` | FULL STACK - MANT.LIC. CITRIX | 30 - TECNOLOGIA | 4791200094 | (2026-01-01 al 2026-31-12) | USD | 288 | Activo |
| `369` | FULL STACK - MANT.LIC. VMWARE - PLATAFORMAS | 30 - TECNOLOGIA | 4791179222 | (2023-01-10 al 2026-31-12) | USD | 190 | Activo |
| `370` | MANTENIMIENTO HW STORAGE NAS/BACKUP | 30 - TECNOLOGIA | 4791187607 | (2024-01-06 al 2026-31-12) | USD | 9 | Activo |
| `371` | SOPORTE Y MANTENIMIENTO DEL HW  Y SW DE NETEZZA ACTUAL | 30 - TECNOLOGIA | 4791189927 | (2024-01-12 al 2026-30-11) | USD | 215 | Activo |
| `372` | AM LEGADOS PRODUCCION CORRECTIVO LEGADOS | 30 - TECNOLOGIA | 3300285984 | (2025-01-06 al 2026-31-12) | PEN | 24 | Activo |
| `373` | SOPORTE PLATAFORMA TRAZABILIDAD | 30 - TECNOLOGIA | 3300299865 | (2025-01-12 al 2026-31-12) | USD | 289 | Activo |
| `374` | SOPORTE PLATAFORMA LEGATO | 30 - TECNOLOGIA | 3300301754 | (2026-19-02 al 2029-18-02) | USD | 290 | Activo |
| `375` | TERADATA VANTANGE | 30 - TECNOLOGIA | 3300298633 | (2025-18-12 al 2028-17-12) | USD | 291 | Activo |
| `376` | SOPORTE ESPECIALIZADO N3 (ESCALAMIENTO, INCIDENCIAS, CAMBIOS CONFIGURACIÃ³N | 30 - TECNOLOGIA | 4791192906 | (2025-01-02 al 2027-30-06) | USD | 271 | Activo |
| `377` | LICENCIAS SSL Y ANTIVIRUS (PANDA) | 30 - TECNOLOGIA | 3300301017 | (2026-01-01 al 2026-31-12) | PEN | 292 | Activo |
| `378` | SOPORTE DAAS Y CAMPAÃ±AS - MES | 30 - TECNOLOGIA | 3300299149 | (2026-01-01 al 2027-31-12) | PEN | 293 | Activo |
| `379` | TRASLADO DE EQUIPOS | 30 - TECNOLOGIA | 3300301129 | (2026-01-02 al 2027-31-10) | PEN | 245 | Activo |
| `380` | MANT.LIC. ORACLE | 30 - TECNOLOGIA | 4791195642 | (2025-01-06 al 2026-31-05) | USD | 294 | Activo |
| `381` | IMPLEMENTACION PLATAF DIAGNOSTICO 2026: | 30 - TECNOLOGIA | 3300301705 | (2026-10-02 al 2027-31-12) | USD | 219 | Activo |
| `382` | DIRECTORES FULL STACK | 30 - TECNOLOGIA | 4791154091 | (2021-01-10 al 2026-31-10) | USD | 295 | Activo |
| `383` | HW SOPORTE HW DIRECTORES SAN | 30 - TECNOLOGIA | 4791182915 | (2023-01-10 al 2026-31-12) | USD | 295 | Activo |
| `384` | SOPORTE SBC CONTACT CENTER 22.01.2026 21.02.2026 | 30 - TECNOLOGIA | 4791200711 | (2026-22-01 al 2026-31-08) | USD | 270 | Activo |
| `385` | RENOVACIÃ³N SOPORTE CONTROL-M | 30 - TECNOLOGIA | 4791200363 | (2025-01-10 al 2028-30-09) | USD | 209 | Activo |
| `386` | MANT.LIC. IMSS | 30 - TECNOLOGIA | 4791191372 | (2025-01-01 al 2026-31-12) | USD | 296 | Activo |
| `387` | SOPORTE APPOLO | 30 - TECNOLOGIA | 3300299959 | (2026-01-01 al 2026-31-10) | PEN | 238 | Activo |
| `388` | SEGURIDAD-CYBERSECURITY DE RED | 30 - TECNOLOGIA | 4791185803 | (2024-01-06 al 2026-31-03) | USD | 204 | Activo |
| `389` | EXPRESS ROUTER TRAMO INTERNACIONAL - INCREMENTAL 1800 MEGA | 30 - TECNOLOGIA | 9201608918 | (2026-01-06 al 2026-31-12) | USD | 272 | Activo |
| `390` | MANT.LIC. ARC GIS | 30 - TECNOLOGIA | 3300300170 | (2026-01-01 al 2026-31-12) | PEN | 297 | Activo |
| `391` | HERRAMIENTA DE TRANSFORMACIÃ“N DIGITAL-LICENCIAS JIRA | 30 - TECNOLOGIA | 4791198394 | (2025-01-09 al 2026-30-09) | USD | 298 | Activo |
| `392` | LICENCIAS IBM COGNOS ICM VARICENT FS | 30 - TECNOLOGIA | 4791194205 | (2025-01-02 al 2027-30-06) | USD | 299 | Activo |
| `393` | LICENCIA MAGENTO | 30 - TECNOLOGIA | 4791190141 | (2024-01-11 al 2027-30-11) | USD | 300 | Activo |
| `394` | LICENCIAS TOA -ORACLE | 30 - TECNOLOGIA | 3300256297 | (2026-01-04 al 2027-30-04) | PEN | 294 | Activo |
| `395` | INTERNET PARA TODOS | 32 - BYS IPT | 3300303129 | (06-04-26 al 30-12-26) | PEN | 301 | Activo |
| `396` | RENOVACIÃ³N LICENCIAMIENTO | 30 - TECNOLOGIA | 3300303090 | (31-12-25 al 31-12-27) | USD | 206 | Activo |
| `397` | SOPORTE HFC-BP 2026 | 30 - TECNOLOGIA | 3300303138 | (31-12-25 al 30-11-26) | USD | 237 | Activo |
| `398` | SERV. ARRENDAMIENTO DE FIBRA OPTICA AGUAS CALIENTES â€“SANTA ANA (QUILLABAMBA) | 30 - TECNOLOGIA | 3300284410 | (2026-01-01 al 2029-31-01) | USD | 302 | Activo |
| `399` | O&M ATN S.A | 30 - TECNOLOGIA | 3300020750 | (2012-01-11 al 2041-11-01) | USD | 303 | Activo |
| `400` | O&M FO REDESUR | 30 - TECNOLOGIA | 3300278299 | (2012-01-09 al 2031-18-03) | PEN | 304 | Activo |
| `401` | O&M CONTRATO PRIMER USUFRUCTO, TRAMO 1 (PUCALLPA - OROYA) | 30 - TECNOLOGIA | 3300021099 | (2012-01-11 al 2032-31-10) | USD | 305 | Activo |
| `402` | O&M CONTRATO PRIMER USUFRUCTO, TRAMO 7  (TORRE 190 - AYACUCHO) | 30 - TECNOLOGIA | 3300021109 | (2013-01-03 al 2033-28-02) | USD | 305 | Activo |
| `403` | TRAMO NOR ORIENTE (LIMA - PIURA) | 30 - TECNOLOGIA | 3300020794 | (2012-01-11 al 2032-31-10) | USD | 305 | Activo |
| `404` | O&M CONTRATO TERCER USUFRUCTO, TRAMO TARAPOTO-MOYOBAMBA | 30 - TECNOLOGIA | 3300073947 | (2015-01-01 al 2034-31-12) | USD | 305 | Activo |
| `405` | SOPORTE PLATAFORMA VMS | 30 - TECNOLOGIA | 3300301250 | (03-02-26 al 02-04-27) | USD | 244 | Activo |
| `406` | CERTIFICACIÃ³N DIGITAL CONTRATO | 30 - TECNOLOGIA | 33300273973 | (31-05-24 al 30-05-26) | PEN | 210 | Activo |
| `407` | SOPORTE A LA PLATAFORMA DE MENSAJERÃA CATV CAMPAIGN MANAGER | 30 - TECNOLOGIA | 3300303291 | (31-03-26 al 30-03-27) | USD | 306 | Activo |
| `408` | CIME | 9 - AA | 3300303581 | (05-05-26 al 30-07-26) | USD | 27 | Activo |
| `409` | ENERGIA MAT | 10 - FZA | 3300303598 | (05-05-26 al 30-07-26) | USD | 58 | Activo |
| `410` | MEASURING ENGINEER | 17 - CORE IP | 3300303589 | (04-05-26 al 30-12-26) | USD | 307 | Inactivo |
| `411` | MEASURING ENGINEER | 17 - CORE IP | 3300303847 | (04-05-26 al 02-12-26) | USD | 307 | Activo |
| `412` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU3177 | (2019-07-06 al 2029-06-06) | PEN | 308 | Activo |
| `413` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU2794 | (2025-28-01 al 2030-27-01) | PEN | 309 | Activo |
| `414` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU544 | (2025-31-08 al 2030-30-08) | USD | 310 | Activo |
| `415` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2021TPERU3475 | (2023-11-01 al 2031-10-01) | PEN | 311 | Activo |
| `416` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU2986 | (2016-14-04 al 2026-13-04) | USD | 312 | Activo |
| `417` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU3195 | (2023-01-10 al 2026-30-09) | USD | 313 | Activo |
| `418` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU3065 | (2023-01-10 al 2026-30-09) | USD | 313 | Activo |
| `419` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2023TPERU3750 | (2018-06-11 al 2028-05-11) | PEN | 314 | Activo |
| `420` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU2615 | (2024-01-08 al 2026-31-07) | USD | 315 | Activo |
| `421` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU2875 | (2024-19-11 al 2026-18-11) | USD | 315 | Activo |
| `422` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU3169 | (2019-21-06 al 2026-20-06) | USD | 315 | Activo |
| `423` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU2604 | (2025-01-01 al 2026-31-12) | USD | 315 | Activo |
| `424` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU3168 | (2024-27-05 al 2026-26-05) | USD | 315 | Activo |
| `425` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU3034 | (2019-23-01 al 2029-22-01) | PEN | 316 | Activo |
| `426` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU945 | (2025-01-01 al 2029-31-12) | USD | 317 | Activo |
| `427` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU139 | (2025-19-09 al 2029-18-09) | USD | 318 | Activo |
| `428` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2023TPERU3821 | (2025-01-06 al 2035-31-05) | USD | 319 | Activo |
| `429` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU556 | (2017-01-10 al 2027-30-09) | USD | 320 | Activo |
| `430` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU1853 | (2019-17-02 al 2029-16-02) | USD | 321 | Activo |
| `431` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2026TPERU4401 | (2025-28-06 al 2030-27-06) | PEN | 322 | Activo |
| `432` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU1637 | (2023-01-10 al 2026-30-11) | USD | 323 | Activo |
| `433` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU3147 | (2023-15-01 al 2028-14-01) | PEN | 324 | Activo |
| `434` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2020TPERU3410 | (2020-01-10 al 2030-30-09) | PEN | 325 | Activo |
| `435` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2024TPERU4070 | (2024-01-01 al 2026-31-12) | PEN | 326 | Activo |
| `436` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU2022 | (2023-01-07 al 2033-30-06) | USD | 327 | Activo |
| `437` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU635 | (2023-16-12 al 2033-15-12) | USD | 328 | Activo |
| `438` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2020TPERU3313 | (2023-15-04 al 2028-14-04) | USD | 329 | Activo |
| `439` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU1498 | (2024-02-11 al 2027-01-11) | PEN | 330 | Activo |
| `440` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU1585 | (2022-05-08 al 2027-04-08) | USD | 331 | Activo |
| `441` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU605 | (2022-01-12 al 2026-30-11) | USD | 332 | Activo |
| `442` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU1492 | (2016-22-04 al 2026-21-04) | USD | 333 | Activo |
| `443` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU3176 | (2023-01-02 al 2029-31-01) | USD | 334 | Activo |
| `444` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU1372 | (2024-04-02 al 2029-03-02) | USD | 335 | Activo |
| `445` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU2858 | (2021-18-10 al 2027-17-10) | PEN | 336 | Activo |
| `446` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU1508 | (2024-04-02 al 2029-03-02) | USD | 337 | Activo |
| `447` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU473 | (2024-15-08 al 2029-14-08) | USD | 338 | Activo |
| `448` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU698 | (2023-16-11 al 2026-15-11) | PEN | 339 | Activo |
| `449` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU594 | (2019-01-10 al 2027-30-09) | PEN | 340 | Activo |
| `450` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU3090 | (2019-01-03 al 2029-28-02) | USD | 341 | Activo |
| `451` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU3089 | (2019-01-03 al 2029-28-02) | USD | 341 | Activo |
| `452` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2020TPERU3202 | (2024-28-12 al 2029-27-12) | USD | 341 | Activo |
| `453` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2020TPERU3201 | (2024-28-12 al 2029-27-12) | USD | 341 | Activo |
| `454` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2020TPERU3199 | (2024-28-12 al 2029-27-12) | USD | 341 | Activo |
| `455` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2020TPERU3200 | (2024-28-12 al 2029-27-12) | USD | 341 | Activo |
| `456` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU2514 | (2018-22-06 al 2028-21-06) | USD | 341 | Activo |
| `457` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU3000 | (2018-10-10 al 2028-09-10) | USD | 341 | Activo |
| `458` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU3001 | (2018-10-10 al 2028-09-10) | USD | 341 | Activo |
| `459` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU2999 | (2018-10-10 al 2028-09-10) | USD | 341 | Activo |
| `460` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU3002 | (2018-10-10 al 2028-09-10) | USD | 341 | Activo |
| `461` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU141 | (2021-17-06 al 2031-16-06) | USD | 342 | Activo |
| `462` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU2813 | (2022-01-02 al 2032-30-01) | PEN | 343 | Activo |
| `463` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU52 | (2023-08-07 al 2028-07-07) | PEN | 343 | Activo |
| `464` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU3091 | (2025-01-12 al 2035-30-11) | PEN | 344 | Activo |
| `465` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2024TPERU3845 | (2022-09-07 al 2029-08-07) | PEN | 345 | Activo |
| `466` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU3181 | (2019-24-07 al 2029-23-07) | PEN | 346 | Activo |
| `467` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2024TPERU4071 | (2024-01-05 al 2029-31-12) | PEN | 347 | Activo |
| `468` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU2740 | (2017-01-06 al 2027-31-05) | PEN | 348 | Activo |
| `469` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2023TPERU3738 | (2018-17-03 al 2028-16-03) | PEN | 349 | Activo |
| `470` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2026TPERU4405 | (2025-05-06 al 2035-04-06) | PEN | 350 | Activo |
| `471` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2024TPERU3961 | (2020-01-08 al 2030-31-08) | USD | 351 | Activo |
| `472` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU1470 | (2024-01-01 al 2034-31-12) | PEN | 352 | Activo |
| `473` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2023TPERU3796 | (2024-01-01 al 2029-31-12) | USD | 353 | Activo |
| `474` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU1538 | (2020-12-03 al 2026-11-03) | USD | 354 | Activo |
| `475` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2023TPERU3789 | (2022-01-06 al 2032-31-05) | PEN | 355 | Activo |
| `476` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2023TPERU3790 | (2023-01-06 al 2033-31-05) | USD | 356 | Activo |
| `477` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU3026 | (2024-01-01 al 2028-31-12) | PEN | 357 | Activo |
| `478` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU1934 | (2022-25-03 al 2027-24-03) | PEN | 358 | Activo |
| `479` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU752 | (2019-16-10 al 2026-15-10) | USD | 359 | Activo |
| `480` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU2932 | (2018-12-11 al 2028-11-11) | PEN | 360 | Activo |
| `481` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU653 | (2025-26-10 al 2030-25-10) | PEN | 361 | Activo |
| `482` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2022TPERU3680 | (2022-01-01 al 2026-31-12) | USD | 362 | Activo |
| `483` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU2867 | (2017-18-10 al 2027-17-10) | PEN | 363 | Activo |
| `484` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2022TPERU3704 | (2022-01-08 al 2028-31-07) | PEN | 364 | Activo |
| `485` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU2126 | (2016-31-05 al 2026-30-04) | PEN | 365 | Activo |
| `486` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2020TPERU3405 | (2025-20-08 al 2030-19-08) | PEN | 366 | Activo |
| `487` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU1699 | (2021-23-03 al 2031-22-03) | USD | 367 | Activo |
| `488` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU562 | (2021-01-07 al 2027-30-06) | USD | 368 | Activo |
| `489` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU2035 | (2018-06-05 al 2028-05-05) | USD | 369 | Activo |
| `490` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU1864 | (2024-14-04 al 2029-13-04) | USD | 370 | Activo |
| `491` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU2865 | (2022-31-03 al 2028-30-03) | USD | 371 | Activo |
| `492` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2020TPERU3263 | (2020-02-01 al 2029-31-12) | USD | 372 | Activo |
| `493` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU391 | (2021-21-09 al 2026-20-09) | USD | 373 | Activo |
| `494` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU1120 | (2017-18-04 al 2027-17-04) | USD | 374 | Activo |
| `495` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU2776 | (2018-30-10 al 2028-29-09) | USD | 375 | Activo |
| `496` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU483 | (2022-09-03 al 2032-08-03) | PEN | 376 | Activo |
| `497` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU1174 | (2022-02-05 al 2028-01-05) | USD | 377 | Activo |
| `498` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU2091 | (2023-24-06 al 2033-23-06) | USD | 378 | Activo |
| `499` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU1599 | (2025-20-11 al 2030-19-11) | USD | 379 | Activo |
| `500` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU1483 | (2025-31-07 al 2027-01-08) | USD | 380 | Activo |
| `501` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU1595 | (2022-21-03 al 2032-20-03) | USD | 381 | Activo |
| `502` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU1478 | (2025-09-04 al 2030-08-04) | PEN | 382 | Activo |
| `503` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2021TPERU3527 | (2017-24-05 al 2027-23-05) | USD | 383 | Activo |
| `504` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU55 | (2023-17-07 al 2028-17-07) | PEN | 384 | Activo |
| `505` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2026TPERU4402 | (2025-01-10 al 2028-30-09) | PEN | 385 | Activo |
| `506` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU1080 | (2025-01-12 al 2026-30-11) | USD | 386 | Activo |
| `507` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | ID SJ2026TPERU4381 | (2025-04-12 al 2030-03-12) | USD | 387 | Activo |
| `508` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU643 | (2023-04-10 al 2032-03-10) | USD | 388 | Activo |
| `509` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU1047 | (2023-10-04 al 2033-09-04) | USD | 389 | Activo |
| `510` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2021TPERU3564 | (2023-20-11 al 2027-19-11) | PEN | 390 | Activo |
| `511` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU227 | (2025-12-03 al 2026-11-03) | PEN | 391 | Activo |
| `512` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU196 | (2024-01-01 al 2029-31-12) | USD | 392 | Activo |
| `513` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU673 | (2018-01-12 al 2028-30-11) | USD | 393 | Activo |
| `514` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU633 | (2023-01-08 al 2026-31-07) | USD | 394 | Activo |
| `515` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU2534 | (2024-01-08 al 2029-31-07) | PEN | 395 | Activo |
| `516` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2021TPERU3551 | (2025-01-02 al 2027-31-01) | PEN | 395 | Activo |
| `517` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU3088 | (2023-01-05 al 2028-30-04) | PEN | 396 | Activo |
| `518` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2022TPERU3677 | (2022-17-02 al 2027-16-02) | USD | 397 | Activo |
| `519` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU2798 | (2024-11-10 al 2028-10-10) | PEN | 398 | Activo |
| `520` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU1826 | (2021-26-05 al 2031-25-05) | USD | 399 | Activo |
| `521` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU1084 | (2025-10-03 al 2030-09-03) | USD | 400 | Activo |
| `522` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU3005 | (2024-16-11 al 2028-15-11) | PEN | 401 | Activo |
| `523` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2021TPERU3570 | (2016-02-03 al 2026-01-03) | PEN | 402 | Activo |
| `524` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU3155 | (2019-04-09 al 2029-03-09) | PEN | 403 | Activo |
| `525` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU743 | (2023-16-10 al 2033-15-10) | USD | 404 | Activo |
| `526` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU3170 | (2019-18-09 al 2029-17-09) | PEN | 405 | Activo |
| `527` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU1600 | (2025-16-03 al 2030-15-03) | USD | 406 | Activo |
| `528` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2021TPERU3514 | (2017-16-11 al 2027-15-11) | PEN | 407 | Activo |
| `529` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU45 | (2024-05-08 al 2029-04-08) | PEN | 408 | Activo |
| `530` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU2782 | (2018-01-07 al 2028-30-06) | PEN | 409 | Activo |
| `531` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU1166 | (2024-26-12 al 2029-25-12) | USD | 410 | Activo |
| `532` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU1028 | (2021-04-02 al 2031-03-02) | PEN | 411 | Activo |
| `533` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2020TPERU3351 | (2019-07-08 al 2027-06-08) | USD | 412 | Activo |
| `534` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU629 | (2023-01-08 al 2026-31-07) | USD | 413 | Activo |
| `535` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU1660 | (2024-04-05 al 2029-03-05) | USD | 414 | Activo |
| `536` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU383 | (2021-01-06 al 2031-31-05) | USD | 415 | Activo |
| `537` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU3151 | (2025-08-09 al 2030-07-09) | USD | 416 | Activo |
| `538` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU2703 | (2023-01-11 al 2028-31-10) | PEN | 417 | Activo |
| `539` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU152 | (2017-15-10 al 2027-14-10) | PEN | 418 | Activo |
| `540` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2020TPERU3445 | (2020-10-02 al 2030-10-02) | USD | 419 | Activo |
| `541` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU1408 | (2019-12-03 al 2029-11-03) | USD | 420 | Activo |
| `542` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU642 | (2024-09-09 al 2029-08-09) | USD | 421 | Activo |
| `543` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU370 | (2023-11-12 al 2028-10-12) | USD | 422 | Activo |
| `544` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU3156 | (2019-06-09 al 2029-05-09) | USD | 423 | Activo |
| `545` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU982 | (2023-16-10 al 2033-15-10) | PEN | 424 | Activo |
| `546` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2020TPERU3446 | (2020-10-02 al 2030-10-02) | USD | 425 | Activo |
| `547` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU1919 | (2023-23-04 al 2026-22-04) | USD | 426 | Activo |
| `548` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU3117 | (2024-01-06 al 2029-30-05) | PEN | 427 | Activo |
| `549` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2020TPERU3259 | (2019-23-11 al 2029-22-11) | USD | 428 | Activo |
| `550` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU343 | (2023-19-06 al 2028-18-06) | PEN | 429 | Activo |
| `551` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU334 | (2022-24-07 al 2027-23-07) | USD | 430 | Activo |
| `552` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | ID SJ2025TPERU4378 | (2025-29-10 al 2035-28-10) | USD | 431 | Activo |
| `553` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU3080 | (2018-01-09 al 2028-31-08) | USD | 432 | Activo |
| `554` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU2148 | (2023-05-07 al 2033-04-07) | USD | 433 | Activo |
| `555` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU432 | (2016-08-08 al 2026-07-08) | USD | 434 | Activo |
| `556` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU444 | (2023-21-09 al 2033-20-09) | PEN | 435 | Activo |
| `557` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU110 | (2022-01-08 al 2027-31-07) | USD | 436 | Activo |
| `558` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2020TPERU3406 | (2024-28-03 al 2026-27-10) | PEN | 437 | Activo |
| `559` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2020TPERU3407 | (2024-15-03 al 2026-14-10) | PEN | 437 | Activo |
| `560` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU2878 | (2018-13-11 al 2028-12-11) | USD | 438 | Activo |
| `561` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU1534 | (2023-01-04 al 2033-31-03) | USD | 439 | Activo |
| `562` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2023TPERU3749 | (2022-01-01 al 2027-31-12) | PEN | 440 | Activo |
| `563` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU3141 | (2025-01-01 al 2030-31-12) | PEN | 441 | Activo |
| `564` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU53 | (2021-02-08 al 2027-01-08) | USD | 442 | Activo |
| `565` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2021TPERU3513 | (2020-01-08 al 2026-30-07) | USD | 443 | Activo |
| `566` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2026TPERU4400 | (2025-12-06 al 2035-11-06) | USD | 444 | Activo |
| `567` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU3190 | (2024-28-06 al 2030-27-05) | PEN | 445 | Activo |
| `568` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU1189 | (2024-02-03 al 2034-01-03) | USD | 446 | Activo |
| `569` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU447 | (2023-20-07 al 2033-19-07) | PEN | 447 | Activo |
| `570` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU516 | (2023-21-11 al 2033-20-11) | USD | 448 | Activo |
| `571` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2020TPERU3434 | (2024-01-01 al 2027-31-12) | PEN | 449 | Activo |
| `572` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU2312 | (2025-01-02 al 2027-31-01) | PEN | 450 | Activo |
| `573` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU2311 | (2025-01-02 al 2027-31-01) | PEN | 450 | Activo |
| `574` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2020TPERU3278 | (2023-01-12 al 2026-30-11) | PEN | 450 | Activo |
| `575` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU545 | (2024-01-09 al 2029-31-08) | PEN | 450 | Activo |
| `576` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU1946 | (2025-01-02 al 2027-31-01) | PEN | 450 | Activo |
| `577` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU1836 | (2024-01-03 al 2026-28-02) | PEN | 450 | Activo |
| `578` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU263 | (2025-01-02 al 2027-31-01) | PEN | 450 | Activo |
| `579` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU811 | (2025-01-02 al 2027-31-01) | PEN | 450 | Activo |
| `580` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2021TPERU3553 | (2025-01-02 al 2027-31-01) | PEN | 450 | Activo |
| `581` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2021TPERU3552 | (2025-01-02 al 2027-31-01) | PEN | 450 | Activo |
| `582` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU726 | (2022-01-01 al 2026-31-12) | PEN | 451 | Activo |
| `583` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2022TPERU3638 | (2021-01-10 al 2026-30-09) | USD | 452 | Activo |
| `584` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2026TPERU4396 | (2025-01-11 al 2035-04-04) | USD | 453 | Activo |
| `585` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2020TPERU3364 | (2024-02-10 al 2029-01-10) | USD | 454 | Activo |
| `586` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU2937 | (2019-08-03 al 2029-07-03) | USD | 455 | Activo |
| `587` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU2103 | (2025-01-07 al 2030-30-06) | USD | 456 | Activo |
| `588` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU1522 | (2023-28-04 al 2029-27-04) | USD | 457 | Activo |
| `589` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU723 | (2022-29-06 al 2027-28-06) | PEN | 458 | Activo |
| `590` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU63 | (2022-24-11 al 2027-23-11) | USD | 459 | Activo |
| `591` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU2152 | (2023-23-07 al 2028-22-07) | USD | 460 | Activo |
| `592` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU950 | (2020-21-12 al 2030-21-12) | USD | 461 | Activo |
| `593` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU2331 | (2021-22-06 al 2026-21-06) | PEN | 462 | Activo |
| `594` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU2139 | (2021-25-05 al 2026-26-05) | USD | 463 | Activo |
| `595` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2022TPERU3683 | (2021-01-11 al 2031-31-10) | PEN | 464 | Activo |
| `596` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU615 | (2023-25-10 al 2033-24-10) | USD | 465 | Activo |
| `597` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU1081 | (2024-22-09 al 2027-21-09) | PEN | 466 | Activo |
| `598` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2025TPERU4160 | (2017-01-01 al 2026-31-12) | PEN | 467 | Activo |
| `599` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2025TPERU4379 | (2025-09-09 al 2035-08-09) | USD | 468 | Activo |
| `600` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU3118 | (2019-05-07 al 2029-04-07) | PEN | 469 | Activo |
| `601` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU185 | (2021-01-11 al 2026-31-10) | USD | 470 | Activo |
| `602` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU644 | (2025-11-09 al 2035-10-09) | USD | 471 | Activo |
| `603` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2022TPERU3715 | (2017-01-01 al 2026-31-12) | PEN | 472 | Activo |
| `604` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU1689 | (2016-01-04 al 2026-31-03) | USD | 473 | Activo |
| `605` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2021TPERU3543 | (2025-01-02 al 2027-31-01) | PEN | 474 | Activo |
| `606` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2026TPERU4407 | (2025-07-06 al 2030-06-06) | PEN | 475 | Activo |
| `607` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU566 | (2025-19-09 al 2026-18-09) | USD | 476 | Activo |
| `608` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU690 | (2023-01-11 al 2028-31-10) | USD | 477 | Activo |
| `609` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2018TPERU1437 | (2024-09-01 al 2034-08-01) | USD | 478 | Activo |
| `610` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU749 | (2021-01-10 al 2027-30-09) | USD | 479 | Activo |
| `611` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU879 | (2025-14-06 al 2028-13-06) | USD | 480 | Activo |
| `612` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU188 | (2019-08-08 al 2029-07-08) | USD | 481 | Activo |
| `613` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2019TPERU2844 | (2018-21-12 al 2028-20-12) | PEN | 53 | Activo |
| `614` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2021TPERU3515 | (2019-27-11 al 2029-26-11) | USD | 483 | Activo |
| `615` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2020TPERU3392 | (2025-05-02 al 2030-04-02) | PEN | 484 | Activo |
| `616` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU1171 | (2021-02-07 al 2026-01-07) | PEN | 485 | Activo |
| `617` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU438 | (2023-01-07 al 2028-30-06) | USD | 486 | Activo |
| `618` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU1098 | (2025-05-08 al 2035-04-08) | USD | 487 | Activo |
| `619` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU1220 | (2016-19-10 al 2026-18-10) | USD | 488 | Activo |
| `620` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2022TPERU3682 | (2020-12-02 al 2030-11-02) | PEN | 489 | Activo |
| `621` | CONTRATO SITIO PROPIO | 30 - TECNOLOGIA | SJ2017TPERU634 | (2023-24-09 al 2033-24-09) | USD | 490 | Activo |
| `622` | INTERNET PARA TODOS | 2 - RAN | 3300303932 | (25-05-26 al 25-04-27) | PEN | 301 | Activo |
| `623` | HUAWEI | 7 - CAB | 3300303067 | (31-12-25 al 29-06-26) | USD | 9 | Activo |
| `624` | AIRE | 9 - AA | 3300306663 | (02-08-26 al 30-12-26) | USD | 27 | Activo |
| `625` | FUERZA | 10 - FZA | 3300306730 | (16-07-26 al 16-07-27) | USD | 492 | Activo |
| `626` | FUERZA | 10 - FZA | 3300306732 | (16-07-26 al 15-07-27) | USD | 43 | Activo |
| `627` | FUERZA | 10 - FZA | 3300306731 | (16-07-26 al 15-07-27) | USD | 66 | Activo |
| `628` | CAPEX | 30 - TECNOLOGIA | 3300302955 | (21-07-26 al 14-09-26) | PEN | 45 | Inactivo |
| `629` | OPEX | 30 - TECNOLOGIA | 3300302932 | (21-07-26 al 14-09-26) | PEN | 45 | Inactivo |
| `630` | CAPEX_OPEX | 30 - TECNOLOGIA | 3300302933 | (21-07-26 al 14-09-26) | PEN | 46 | Activo |
| `631` | CAPEX_OPEX | 30 - TECNOLOGIA | 3300302934 | (21-07-26 al 14-09-26) | PEN | 50 | Inactivo |
| `632` | CAPEX_OPEX | 30 - TECNOLOGIA | 3300302939 | (21-07-26 al 14-09-26) | PEN | 273 | Inactivo |
| `633` | OPEX | 30 - TECNOLOGIA | 3300306829 | (21-07-26 al 14-09-26) | PEN | 46 | Activo |
| `634` | OPEX | 30 - TECNOLOGIA | 9300306830 | (21-07-26 al 14-09-26) | PEN | 45 | Inactivo |
| `635` | OPEX | 30 - TECNOLOGIA | 9300306828 | (21-07-26 al 14-09-26) | PEN | 50 | Inactivo |
| `636` | OPEX | 30 - TECNOLOGIA | 9300306831 | (21-07-26 al 14-09-26) | PEN | 273 | Inactivo |
| `637` | LAMBAYEQUE | 16 - TRANSPORTE | 3300306448 | (31-07-26 al 30-12-26) | USD | 37 | Activo |
| `638` | LAMBAYEQUE | 16 - TRANSPORTE | 3300306447 | (31-07-26 al 30-12-26) | USD | 493 | Inactivo |
| `639` | TRANSPORTE | 16 - TRANSPORTE | 3300303847 | (31-07-26 al 30-12-26) | USD | 307 | Activo |
| `640` | TRANSPORTE | 16 - TRANSPORTE | 3300303933 | (24-05-26 al 30-12-26) | USD | 9 | Activo |
| `641` | BUCLE DE CLIENTE | 30 - TECNOLOGIA | 3300303975 | (02-06-26 al 01-12-26) | PEN | 273 | Activo |
| `642` | OPEX | 30 - TECNOLOGIA | 3300306831 | (20-07-26 al 13-09-26) | PEN | 273 | Activo |
| `643` | OPEX | 30 - TECNOLOGIA | 3300306830 | (21-07-26 al 14-09-26) | PEN | 45 | Activo |
| `644` | OPEX | 30 - TECNOLOGIA | 3300306828 | (20-07-26 al 13-09-26) | PEN | 50 | Activo |
| `645` | IPTV | 32 - BYS IPT | 3300303932 | (25-05-26 al 29-11-26) | PEN | 301 | Inactivo |
| `646` | LAMBAYEQUE | 16 - TRANSPORTE | 3300306447 | (05-07-26 al 30-12-26) | USD | 493 | Activo |
| `647` | CORE IP | 17 - CORE IP | 3300308831 | (30-08-26 al 30-12-26) | USD | 9 | Activo |

---

## 11. Configuración de ID Producto CAPEX (`config_id_producto_capex`)

> **Definición:** Tabla de configuración canónica que define el identificador de producto de telecomunicaciones predeterminado en SAP/HubLean para la imputación de solicitudes y órdenes de compra bajo modalidad de inversión de capital (**CAPEX**) en Más Despliegue.

| ID (`id`) | ID Producto (`id_producto`) | Estado (`id_estado`) | Descripción / Uso Operativo |
|:---:|:---:|:---:|---|
| `1` | `5000045046` | Activo (`1`) | Producto estándar predeterminado para imputación de órdenes CAPEX en Más Despliegue |

---

## 12. Homologación y Derivación de Cuenta Contable a ID Producto (`cuenta_x_producto`)

> **Definición:** Matriz relacional de mapeo contable que homologa cada Cuenta Contable de gasto operativo (**OPEX**) con su correspondiente Identificador de Producto (`id_producto`). Esta tabla es consultada durante la atención o resolución de quiebres presupuestales con cambio de cuenta para contratos específicos (particularmente Contrato Padre **SBE** - `id_contrato_padre = 1`), asegurando la consistencia entre la cuenta y el catálogo de productos de telecomunicaciones.

| Cuenta Contable (`cuenta`) | ID Producto Homólogo (`id_producto`) | Estado (`estado`) |
|:---:|:---:|:---:|
| `6070000000` | `5000064989` | Activo (`1`) |
| `6210000000` | `5000046200` | Activo (`1`) |
| `6220103000` | `5000045046` | Activo (`1`) |
| `6220104000` | `5055005119` | Activo (`1`) |
| `6220201000` | `5000023843` | Activo (`1`) |
| `6220499020` | `5000045046` | Activo (`1`) |
| `6230199000` | `5000045046` | Activo (`1`) |
| `6239901000` | `5000045046` | Activo (`1`) |
| `6239902000` | `5000045046` | Activo (`1`) |
| `6239999000` | `5000047088` | Activo (`1`) |
