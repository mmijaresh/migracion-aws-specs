# Catálogo Maestro SSOT: Perfiles, Permisos y Matriz de Accesos (Red Fija)

> **Ubicación Oficial:** `01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md`  
> **Fuente de Verdad Universal (SSOT):** Mapeo relacional integral de roles RBAC, rutas HTTP, políticas de Segregación de Funciones (SoD) y matriz de autorizaciones para la arquitectura cloud target AWS (Spring Boot 3 / Angular HubLean) y trazabilidad con el sistema legado.

---

## 📊 Resumen Ejecutivo del Catálogo Maestro

| Métrica / Dimensión | Valor Consolidado | Descripción / Criterio de Gobernanza |
|:---|:---:|:---|
| **Total de Perfiles Catalogados** | **150** | Universo total de roles (85 Legados Inactivos + 59 Nuevos Activos en Producción + 6 Control Histórico). |
| **Perfiles Activos en Producción (Cloud Target)** | **59** | Roles autorizados para el acceso a microservicios Spring Boot 3 y frontend HubLean. |
| **Perfiles Antiguos Inactivos (Deprecados)** | **91** | Roles del sistema legado PHP PlanObra desactivados (`Estado: INACTIVO`) para mitigar elevación de privilegios. |
| **Total de Módulos y Rutas Web Únicas** | **264** | Catálogo exhaustivo de interfaces, bandejas de gestión, APIs y endpoints web. |
| **Módulos Operativos en Perfiles Activos** | **162** | Funcionalidades activas actualmente en operación en la red fija y móvil. |
| **Módulos Legados / Solo Inactivos** | **102** | Rutas y formularios antiguos en desuso preservados para trazabilidad histórica. |
| **Total de Asignaciones Perfil-Permiso** | **2.459** | Matriz relacional de autorizaciones auditadas en `permisos_perfil.txt`. |

---

## 👤 1. Catálogo General de Perfiles de Usuario (`perfil`)

A continuación se lista la totalidad de los 150 perfiles identificados en el ecosistema de Red Fija, ordenados por su identificador oficial de base de datos (`idPerfil`). Se destaca su tipología (`Nuevo` vs `Antiguo`), su estado operativo actual (`ACTIVO` en cloud vs `INACTIVO` legado) y el volumen de módulos accesibles.

| ID Perfil (`idPerfil`) | Nombre del Perfil / Rol RBAC | Tipo | Estado Operativo | Permisos Asignados | Familia / Dominio Funcional |
|:---:|:---|:---:|:---:|:---:|:---|
| `3` | **TELEFONICA** | *Antiguo* | *INACTIVO* | `26 permisos` | Legado PHP PlanObra (Deprecado) |
| `4` | **ADMINISTRADOR** | *Antiguo* | *INACTIVO* | `255 permisos` | Legado PHP PlanObra (Deprecado) |
| `5` | **EECC** | *Antiguo* | *INACTIVO* | `27 permisos` | Legado PHP PlanObra (Deprecado) |
| `8` | **APROBADORES** | *Antiguo* | *INACTIVO* | `19 permisos` | Legado PHP PlanObra (Deprecado) |
| `9` | **DISENO** | *Antiguo* | *INACTIVO* | `57 permisos` | Legado PHP PlanObra (Deprecado) |
| `10` | **GESTOR VIP** | *Antiguo* | *INACTIVO* | `92 permisos` | Legado PHP PlanObra (Deprecado) |
| `11` | **INSPECCION** | *Antiguo* | *INACTIVO* | `15 permisos` | Legado PHP PlanObra (Deprecado) |
| `12` | **CUADRILLA** | *Antiguo* | *INACTIVO* | `9 permisos` | Legado PHP PlanObra (Deprecado) |
| `13` | **EECC PIN** | *Antiguo* | *INACTIVO* | `18 permisos` | Legado PHP PlanObra (Deprecado) |
| `16` | **TELEFONICA DUO** | *Antiguo* | *INACTIVO* | `54 permisos` | Legado PHP PlanObra (Deprecado) |
| `17` | **EECC DUO** | *Antiguo* | *INACTIVO* | `26 permisos` | Legado PHP PlanObra (Deprecado) |
| `19` | **EECC DISENO** | *Antiguo* | *INACTIVO* | `24 permisos` | Legado PHP PlanObra (Deprecado) |
| `20` | **CUENTAS** | *Antiguo* | *INACTIVO* | `18 permisos` | Legado PHP PlanObra (Deprecado) |
| `21` | **CONSULTOR** | *Antiguo* | *INACTIVO* | `15 permisos` | Legado PHP PlanObra (Deprecado) |
| `22` | **EECC BUSCADOR** | *Antiguo* | *INACTIVO* | `12 permisos` | Legado PHP PlanObra (Deprecado) |
| `26` | **INSPECTOR TDP** | *Antiguo* | *INACTIVO* | `4 permisos` | Legado PHP PlanObra (Deprecado) |
| `27` | **PRESUPUESTO** | *Antiguo* | *INACTIVO* | `20 permisos` | Legado PHP PlanObra (Deprecado) |
| `28` | **CERTIFICACION** | *Antiguo* | *INACTIVO* | `22 permisos` | Legado PHP PlanObra (Deprecado) |
| `29` | **LOGISTICA** | *Antiguo* | *INACTIVO* | `10 permisos` | Legado PHP PlanObra (Deprecado) |
| `30` | **OPERACION VIP** | *Antiguo* | *INACTIVO* | `7 permisos` | Legado PHP PlanObra (Deprecado) |
| `32` | **CONSULTOR CV** | *Antiguo* | *INACTIVO* | `11 permisos` | Legado PHP PlanObra (Deprecado) |
| `33` | **VALIDADOR TDP** | *Antiguo* | *INACTIVO* | `21 permisos` | Legado PHP PlanObra (Deprecado) |
| `34` | **GESTOR SISEGO** | *Antiguo* | *INACTIVO* | `19 permisos` | Legado PHP PlanObra (Deprecado) |
| `35` | **CONSULTOR COTIZACIONES** | *Antiguo* | *INACTIVO* | `10 permisos` | Legado PHP PlanObra (Deprecado) |
| `36` | **JEFE DE CUADRILLA** | *Antiguo* | *INACTIVO* | `1 permisos` | Legado PHP PlanObra (Deprecado) |
| `37` | **TECNICO** | *Antiguo* | *INACTIVO* | `4 permisos` | Legado PHP PlanObra (Deprecado) |
| `38` | **GESTOR VALIDADOR** | *Antiguo* | *INACTIVO* | `4 permisos` | Legado PHP PlanObra (Deprecado) |
| `39` | **DESPACHADOR** | *Antiguo* | *INACTIVO* | `1 permisos` | Legado PHP PlanObra (Deprecado) |
| `40` | **TRACKING** | *Antiguo* | *INACTIVO* | `1 permisos` | Legado PHP PlanObra (Deprecado) |
| `41` | **GESTOR** | *Antiguo* | *INACTIVO* | `5 permisos` | Legado PHP PlanObra (Deprecado) |
| `42` | **DESPACHADOR (LEGACY)** | *Antiguo* | *INACTIVO* | `0 permisos` | Legado PHP PlanObra (Deprecado) |
| `43` | **ROBOT SAP** | *Antiguo* | *INACTIVO* | `8 permisos` | Legado PHP PlanObra (Deprecado) |
| `44` | **SIOM** | *Antiguo* | *INACTIVO* | `9 permisos` | Legado PHP PlanObra (Deprecado) |
| `45` | **CAP** | *Antiguo* | *INACTIVO* | `104 permisos` | Legado PHP PlanObra (Deprecado) |
| `46` | **ADMIN HFC** | *Antiguo* | *INACTIVO* | `8 permisos` | Legado PHP PlanObra (Deprecado) |
| `47` | **ACELERA** | *Antiguo* | *INACTIVO* | `4 permisos` | Legado PHP PlanObra (Deprecado) |
| `48` | **EECC MANTENIMIENTO** | *Antiguo* | *INACTIVO* | `4 permisos` | Legado PHP PlanObra (Deprecado) |
| `49` | **HUBLEAN MANTENIMIENTO** | *Antiguo* | *INACTIVO* | `0 permisos` | Legado PHP PlanObra (Deprecado) |
| `50` | **OC MANTENIMIENTO** | *Antiguo* | *INACTIVO* | `6 permisos` | Legado PHP PlanObra (Deprecado) |
| `51` | **VALIDADOR PQT** | *Antiguo* | *INACTIVO* | `7 permisos` | Legado PHP PlanObra (Deprecado) |
| `52` | **ADM CAP** | *Antiguo* | *INACTIVO* | `13 permisos` | Legado PHP PlanObra (Deprecado) |
| `53` | **GESTOR PRESUPUESTAL** | *Antiguo* | *INACTIVO* | `8 permisos` | Legado PHP PlanObra (Deprecado) |
| `54` | **GESTOR CERTIFICACION** | *Antiguo* | *INACTIVO* | `11 permisos` | Legado PHP PlanObra (Deprecado) |
| `55` | **GESTOR OPEX** | *Antiguo* | *INACTIVO* | `5 permisos` | Legado PHP PlanObra (Deprecado) |
| `56` | **GESTOR EECC MOVIL** | *Antiguo* | *INACTIVO* | `8 permisos` | Legado PHP PlanObra (Deprecado) |
| `57` | **GESTOR MOVIL TELEFONICA** | *Antiguo* | *INACTIVO* | `11 permisos` | Legado PHP PlanObra (Deprecado) |
| `58` | **EECC INTEGRAL** | *Antiguo* | *INACTIVO* | `14 permisos` | Legado PHP PlanObra (Deprecado) |
| `59` | **REGISTRADOR AVERIAS** | *Antiguo* | *INACTIVO* | `1 permisos` | Legado PHP PlanObra (Deprecado) |
| `60` | **GESTOR AVERIAS** | *Antiguo* | *INACTIVO* | `7 permisos` | Legado PHP PlanObra (Deprecado) |
| `61` | **ADMINISTRADOR MNTTO** | *Antiguo* | *INACTIVO* | `7 permisos` | Legado PHP PlanObra (Deprecado) |
| `62` | **TECNICO AVERIAS** | *Antiguo* | *INACTIVO* | `1 permisos` | Legado PHP PlanObra (Deprecado) |
| `63` | **GESTOR POSTES** | *Antiguo* | *INACTIVO* | `6 permisos` | Legado PHP PlanObra (Deprecado) |
| `64` | **ROBOT OC** | *Antiguo* | *INACTIVO* | `9 permisos` | Legado PHP PlanObra (Deprecado) |
| `65` | **GESTOR PANGEACO** | *Antiguo* | *INACTIVO* | `16 permisos` | Legado PHP PlanObra (Deprecado) |
| `66` | **EECC PANGEACO** | *Antiguo* | *INACTIVO* | `5 permisos` | Legado PHP PlanObra (Deprecado) |
| `67` | **ACCESO MOVIL** | *Antiguo* | *INACTIVO* | `1 permisos` | Legado PHP PlanObra (Deprecado) |
| `68` | **DESPLIEGUE +** | *Antiguo* | *INACTIVO* | `2 permisos` | Legado PHP PlanObra (Deprecado) |
| `69` | **PANGEA FTTH** | *Antiguo* | *INACTIVO* | `16 permisos` | Legado PHP PlanObra (Deprecado) |
| `70` | **LIBERADOR RPA OC** | *Antiguo* | *INACTIVO* | `5 permisos` | Legado PHP PlanObra (Deprecado) |
| `71` | **CONTROLLER CAP** | *Antiguo* | *INACTIVO* | `5 permisos` | Legado PHP PlanObra (Deprecado) |
| `72` | **HUBLEAN AMBOS** | *Antiguo* | *INACTIVO* | `6 permisos` | Legado PHP PlanObra (Deprecado) |
| `73` | **SOLO HUBLEAN** | *Antiguo* | *INACTIVO* | `3 permisos` | Legado PHP PlanObra (Deprecado) |
| `74` | **HUBLEAN DASHABORD OC** | *Antiguo* | *INACTIVO* | `2 permisos` | Legado PHP PlanObra (Deprecado) |
| `75` | **DISENO MAN. PLANTA** | *Antiguo* | *INACTIVO* | `18 permisos` | Legado PHP PlanObra (Deprecado) |
| `76` | **OBRA MAN. PLANTA** | *Antiguo* | *INACTIVO* | `9 permisos` | Legado PHP PlanObra (Deprecado) |
| `77` | **VALD MAN PLANTA** | *Antiguo* | *INACTIVO* | `25 permisos` | Legado PHP PlanObra (Deprecado) |
| `78` | **GESTOR VR** | *Antiguo* | *INACTIVO* | `4 permisos` | Legado PHP PlanObra (Deprecado) |
| `79` | **DISENO OPERACIONES** | *Antiguo* | *INACTIVO* | `1 permisos` | Legado PHP PlanObra (Deprecado) |
| `80` | **SUPPORT CHANNEL** | *Antiguo* | *INACTIVO* | `0 permisos` | Legado PHP PlanObra (Deprecado) |
| `81` | **CERTIFICATION SUPPORT** | *Antiguo* | *INACTIVO* | `0 permisos` | Legado PHP PlanObra (Deprecado) |
| `82` | **GESTOR PRESUPUESTO MANT.** | *Antiguo* | *INACTIVO* | `1 permisos` | Legado PHP PlanObra (Deprecado) |
| `83` | **GESTOR B2B** | *Antiguo* | *INACTIVO* | `28 permisos` | Legado PHP PlanObra (Deprecado) |
| `84` | **INSPECCION2** | *Antiguo* | *INACTIVO* | `2 permisos` | Legado PHP PlanObra (Deprecado) |
| `85` | **CONSULTOR MAN PLANTA** | *Antiguo* | *INACTIVO* | `6 permisos` | Legado PHP PlanObra (Deprecado) |
| `86` | **GESTOR EECC PEXT** | *Antiguo* | *INACTIVO* | `15 permisos` | Legado PHP PlanObra (Deprecado) |
| `87` | **GESTOR LICENCIA** | *Antiguo* | *INACTIVO* | `4 permisos` | Legado PHP PlanObra (Deprecado) |
| `88` | **GESTOR EECC PIN** | *Antiguo* | *INACTIVO* | `10 permisos` | Legado PHP PlanObra (Deprecado) |
| `89` | **GESTOR DE PAGOS** | *Antiguo* | *INACTIVO* | `5 permisos` | Legado PHP PlanObra (Deprecado) |
| `90` | **COTIZADOR RED** | *Antiguo* | *INACTIVO* | `0 permisos` | Legado PHP PlanObra (Deprecado) |
| `91` | **JEFE DE OBRA EECC** | *Antiguo* | *INACTIVO* | `9 permisos` | Legado PHP PlanObra (Deprecado) |
| `92` | **GESTOR DE OBRA** | *Antiguo* | *INACTIVO* | `56 permisos` | Legado PHP PlanObra (Deprecado) |
| `93` | **OWNER** | *Antiguo* | *INACTIVO* | `3 permisos` | Legado PHP PlanObra (Deprecado) |
| `94` | **JEFE DE OBRA TDP** | *Antiguo* | *INACTIVO* | `14 permisos` | Legado PHP PlanObra (Deprecado) |
| `95` | **GERENTE DE OBRA** | *Antiguo* | *INACTIVO* | `10 permisos` | Legado PHP PlanObra (Deprecado) |
| `96` | **VALIDADOR DE OBRA** | *Antiguo* | *INACTIVO* | `17 permisos` | Legado PHP PlanObra (Deprecado) |
| `97` | **GESTOR GETEC** | *Antiguo* | *INACTIVO* | `19 permisos` | Legado PHP PlanObra (Deprecado) |
| `98` | **GESTOR GETEC PLANI** | *Antiguo* | *INACTIVO* | `0 permisos` | Legado PHP PlanObra (Deprecado) |
| `99` | **CONSULTOR NEW** | *Antiguo* | *INACTIVO* | `5 permisos` | Legado PHP PlanObra (Deprecado) |
| `100` | **GESTOR OO.PP** | *Antiguo* | *INACTIVO* | `14 permisos` | Legado PHP PlanObra (Deprecado) |
| `101` | **SOPORTE** | *Antiguo* | *INACTIVO* | `122 permisos` | Legado PHP PlanObra (Deprecado) |
| `102` | **GESTOR DE QUIEBRES** | *Antiguo* | *INACTIVO* | `3 permisos` | Legado PHP PlanObra (Deprecado) |
| `103` | **PLANESTRATEGICA_RPA** | **Nuevo** | `ACTIVO` | `9 permisos` | Planificación Estratégica |
| `104` | **DESPLIEGUE_APAGADOS_GESTOR** | **Nuevo** | `ACTIVO` | `21 permisos` | Despliegue Red Fija y Móvil |
| `105` | **DESPLIEGUE_ENERGIA_GESTOR** | **Nuevo** | `ACTIVO` | `7 permisos` | Despliegue Red Fija y Móvil |
| `106` | **DESPLIEGUE_SOPORTE** | **Nuevo** | `ACTIVO` | `87 permisos` | Despliegue Red Fija y Móvil |
| `107` | **DESPLIEGUE_ENERGIA_CONTRATAS** | **Nuevo** | `ACTIVO` | `5 permisos` | Despliegue Red Fija y Móvil |
| `108` | **DESPLIEGUE_MOVIL_GESTOR** | **Nuevo** | `ACTIVO` | `7 permisos` | Despliegue Red Fija y Móvil |
| `109` | **DESPLIEGUE_MOVIL_CONTRATAS** | **Nuevo** | `ACTIVO` | `5 permisos` | Despliegue Red Fija y Móvil |
| `110` | **DESPLIEGUE_REDES_GESTOR** | **Nuevo** | `ACTIVO` | `26 permisos` | Despliegue Red Fija y Móvil |
| `111` | **IMPLANTACION_SISEGOS_GESTOR** | **Nuevo** | `ACTIVO` | `10 permisos` | Implantación y SISEGO |
| `112` | **PLANESTRATEGICA_CONTROLADOR** | **Nuevo** | `ACTIVO` | `15 permisos` | Planificación Estratégica |
| `113` | **MAYORISTA_GESTOR** | **Nuevo** | `ACTIVO` | `14 permisos` | Negocio Mayorista |
| `114` | **OYM_CENTROLIMA_GESTOR** | **Nuevo** | `ACTIVO` | `10 permisos` | Operación y Mantenimiento (O&M) |
| `115` | **OYM_NORORIENTE_GESTOR** | **Nuevo** | `ACTIVO` | `14 permisos` | Operación y Mantenimiento (O&M) |
| `116` | **PLANACCESOS_MOVIL_GESTOR** | **Nuevo** | `ACTIVO` | `4 permisos` | Planificación y Accesos |
| `117` | **DESPLIEGUE_APAGADOS_JEFE** | **Nuevo** | `ACTIVO` | `6 permisos` | Despliegue Red Fija y Móvil |
| `118` | **DESPLIEGUE_ENERGIA_JEFE** | **Nuevo** | `ACTIVO` | `6 permisos` | Despliegue Red Fija y Móvil |
| `119` | **DESPLIEGUE_REDES_JEFE** | **Nuevo** | `ACTIVO` | `29 permisos` | Despliegue Red Fija y Móvil |
| `120` | **DESPLIEGUE_GERENTE** | **Nuevo** | `ACTIVO` | `4 permisos` | Despliegue Red Fija y Móvil |
| `121` | **OYM_JEFE** | **Nuevo** | `ACTIVO` | `15 permisos` | Operación y Mantenimiento (O&M) |
| `122` | **OYM_GERENTE** | **Nuevo** | `ACTIVO` | `4 permisos` | Operación y Mantenimiento (O&M) |
| `123` | **PLANACCESOS_GERENTE** | **Nuevo** | `ACTIVO` | `4 permisos` | Planificación y Accesos |
| `124` | **TERRITORIO_PEX_GESTOR** | **Nuevo** | `ACTIVO` | `17 permisos` | Territorio e Ingeniería PEX |
| `125` | **TERRITORIO_PEX_JEFE** | **Nuevo** | `ACTIVO` | `4 permisos` | Territorio e Ingeniería PEX |
| `126` | **TERRITORIO_INGENIERIA_SOPORTE** | **Nuevo** | `ACTIVO` | `93 permisos` | Territorio e Ingeniería PEX |
| `127` | **TERRITORIO_INGENIERIA_CONTRATAS** | **Nuevo** | `ACTIVO` | `44 permisos` | Territorio e Ingeniería PEX |
| `128` | **TERRITORIO_GERENTE** | **Nuevo** | `ACTIVO` | `4 permisos` | Territorio e Ingeniería PEX |
| `129` | **TERRITORIO_INGENIERIA_VERTICAL_GESTOR** | **Nuevo** | `ACTIVO` | `10 permisos` | Territorio e Ingeniería PEX |
| `130` | **TERRITORIO_INGENIERIA_PUBLICAS_GESTOR** | **Nuevo** | `ACTIVO` | `10 permisos` | Territorio e Ingeniería PEX |
| `131` | **TERRITORIO_INGENIERIA_SISEGOS_GESTOR** | **Nuevo** | `ACTIVO` | `12 permisos` | Territorio e Ingeniería PEX |
| `132` | **TERRITORIO_INGENIERIA_JEFE** | **Nuevo** | `ACTIVO` | `49 permisos` | Territorio e Ingeniería PEX |
| `133` | **DESPLIEGUE_MOVIL_JEFE** | **Nuevo** | `ACTIVO` | `3 permisos` | Despliegue Red Fija y Móvil |
| `134` | **PLANACCESOS_HOMOLOGACION_GESTOR** | **Nuevo** | `ACTIVO` | `1 permisos` | Planificación y Accesos |
| `135` | **PLANACCESOS_FIJO_GESTOR** | **Nuevo** | `ACTIVO` | `1 permisos` | Planificación y Accesos |
| `136` | **DESPLIEGUE_REDES_CONTRATAS** | **Nuevo** | `ACTIVO` | `5 permisos` | Despliegue Red Fija y Móvil |
| `137` | **MAYORISTA_JEFE** | **Nuevo** | `ACTIVO` | `4 permisos` | Negocio Mayorista |
| `138` | **MAYORISTA_GERENTE** | **Nuevo** | `ACTIVO` | `3 permisos` | Negocio Mayorista |
| `139` | **DESPLIEGUE_ENERGIA_CONTRATAS_JEFE** | **Nuevo** | `ACTIVO` | `4 permisos` | Despliegue Red Fija y Móvil |
| `140` | **DESPLIEGUE_MOVIL_CONTRATAS_JEFE** | **Nuevo** | `ACTIVO` | `4 permisos` | Despliegue Red Fija y Móvil |
| `141` | **DESPLIEGUE_REDES_CONTRATAS_JEFE** | **Nuevo** | `ACTIVO` | `4 permisos` | Despliegue Red Fija y Móvil |
| `142` | **PLANACCESOS_JEFE** | **Nuevo** | `ACTIVO` | `4 permisos` | Planificación y Accesos |
| `143` | **TERRITORIO_INGENIERIA_CONTRATAS_JEFE** | **Nuevo** | `ACTIVO` | `4 permisos` | Territorio e Ingeniería PEX |
| `144` | **TERRITORIO_INGENIERIA_PIN_GESTOR** | **Nuevo** | `ACTIVO` | `10 permisos` | Territorio e Ingeniería PEX |
| `145` | **TERRITORIO_INGENIERIA_GESTOR** | **Nuevo** | `ACTIVO` | `65 permisos` | Territorio e Ingeniería PEX |
| `146` | **PLANACCESOS_TRANSPORTE_GESTOR** | **Nuevo** | `ACTIVO` | `22 permisos` | Planificación y Accesos |
| `147` | **AUDITORIA_CONSULTOR** | **Nuevo** | `ACTIVO` | `1 permisos` | Soporte, Auditoría y SoD |
| `148` | **TERRITORIO_PEX_SUPERVISOR** | **Nuevo** | `ACTIVO` | `5 permisos` | Territorio e Ingeniería PEX |
| `149` | **TI_SOPORTE** | **Nuevo** | `ACTIVO` | `122 permisos` | Soporte, Auditoría y SoD |
| `150` | **TERRITORIO_PEX_CERTIFICADOR** | **Nuevo** | `ACTIVO` | `14 permisos` | Territorio e Ingeniería PEX |
| `151` | **TERRITORIO_PEX_HFC_OPERACIONES** | **Nuevo** | `ACTIVO` | `38 permisos` | Territorio e Ingeniería PEX |
| `152` | **OYM_SUPERVISOR** | **Nuevo** | `ACTIVO` | `4 permisos` | Operación y Mantenimiento (O&M) |
| `153` | **REDES_GESTOR** | **Nuevo** | `ACTIVO` | `2 permisos` | Gestión de Redes |
| `154` | **CALIDAD_BUCLE_GESTOR** | **Nuevo** | `ACTIVO` | `14 permisos` | Aseguramiento de Calidad |
| `155` | **CALIDAD_SBEFLM_GESTOR** | **Nuevo** | `ACTIVO` | `13 permisos` | Aseguramiento de Calidad |
| `156` | **CALIDAD_BUCLE_GESTOR_APROBADOR** | **Nuevo** | `ACTIVO` | `12 permisos` | Aseguramiento de Calidad |
| `157` | **CALIDAD_SBEFLM_GESTOR_APROBADOR** | **Nuevo** | `ACTIVO` | `13 permisos` | Aseguramiento de Calidad |
| `158` | **CALIDAD_JEFE** | **Nuevo** | `ACTIVO` | `13 permisos` | Aseguramiento de Calidad |
| `159` | **CALIDAD_GERENTE** | **Nuevo** | `ACTIVO` | `4 permisos` | Aseguramiento de Calidad |
| `160` | **DESPLIEGUE_MOVIL_CONTRATAS_REGEVI** | **Nuevo** | `ACTIVO` | `5 permisos` | Despliegue Red Fija y Móvil |
| `161` | **SEGOPE_SOD_ANALISTA** | **Nuevo** | `ACTIVO` | `1 permisos` | Soporte, Auditoría y SoD |

---

## 🔑 2. Catálogo Consolidado de Permisos y Rutas HTTP (`permisos`)

Se detallan los 264 módulos y rutas web identificados en `permisos_perfil.txt`, enriquecidos con su ID de base de datos (`id_permiso`), su categoría funcional de negocio, su estado en el entorno de producción actual y la cantidad de perfiles activos que lo tienen asignado.

| ID Permiso / Ref | Nombre del Módulo / Permiso | Ruta HTTP (`route`) | Categoría Funcional | Estado en Prod. | N° Perfiles Activos |
|:---:|:---|:---|:---|:---:|:---:|
| `11` | **Bandeja Aprob** | `liqui` | Aprobaciones y Validaciones | **Operativo (Activo)** | `7 perfiles` |
| `12` | **Bandeja Pre Aprob** | `preAprob` | Aprobaciones y Validaciones | **Operativo (Activo)** | `4 perfiles` |
| `48` | **Bandeja Validacion Diseño** | `preAprobdi` | Aprobaciones y Validaciones | **Operativo (Activo)** | `6 perfiles` |
| `67` | **Validación Ficha Técnica** | `rftec` | Aprobaciones y Validaciones | *Deprecado (Solo Legado)* | `0 perfiles` |
| `84` | **Liquidación Administrativa** | `liquidise` | Aprobaciones y Validaciones | **Operativo (Activo)** | `2 perfiles` |
| `155` | **Validacion FichaTecnica CV** | `banFTCV` | Aprobaciones y Validaciones | *Deprecado (Solo Legado)* | `0 perfiles` |
| `286` | **Bandeja Validacion de Obras** | `baVaPoPqt` | Aprobaciones y Validaciones | **Operativo (Activo)** | `14 perfiles` |
| `296` | **Bandeja Aprob (OPEX)** | `liquiOpex` | Aprobaciones y Validaciones | **Operativo (Activo)** | `7 perfiles` |
| `388` | **Reporte Validación Promotor** | `repValidacionPromotor` | Aprobaciones y Validaciones | **Operativo (Activo)** | `2 perfiles` |
| `400` | **Validación Reembolsos** | `getBandejaReembolsoLicencia` | Aprobaciones y Validaciones | **Operativo (Activo)** | `3 perfiles` |
| `402` | **Validación Masiva Reembolsos** | `Reembolso/AtencionMasivaOC` | Aprobaciones y Validaciones | **Operativo (Activo)** | `3 perfiles` |
| `REF-503` | **Aprobación Transporte** | `getAprobTransporte` | Aprobaciones y Validaciones | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-506` | **Bandeja Aprobación PO MAT** | `getBandejaAprobPoMatPan` | Aprobaciones y Validaciones | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-524` | **Bandeja Validación Obras Pan** | `getBandejaValObraPan` | Aprobaciones y Validaciones | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-525` | **Bandeja Validados SIOM** | `banValSiom` | Aprobaciones y Validaciones | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-526` | **Bandeja de Aprobacion** | `consultaPreaprobacion` | Aprobaciones y Validaciones | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-531` | **Bandeja de Validacion - Movil** | `banValMov` | Aprobaciones y Validaciones | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-532` | **Bot Validación RRGG** | `getValidacionRegGrafCv` | Aprobaciones y Validaciones | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-566` | **Form. En Aprobacion** | `obtFormularioEnAprobacion` | Aprobaciones y Validaciones | **Operativo (Activo)** | `1 perfiles` |
| `REF-570` | **Form. En Validacion** | `obtFormularioEnValidacion` | Aprobaciones y Validaciones | **Operativo (Activo)** | `1 perfiles` |
| `REF-572` | **Form. Pre Liquidado** | `obtFormularioPreLiquidado` | Aprobaciones y Validaciones | **Operativo (Activo)** | `1 perfiles` |
| `REF-584` | **Liquidación Obra Transporte** | `getLiquidacionOcTransp` | Aprobaciones y Validaciones | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-623` | **Validacion / Edicion CV** | `valInte` | Aprobaciones y Validaciones | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-625` | **Validación Masiva C.Edificios** | `pqtValMasivoN1_N2` | Aprobaciones y Validaciones | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-626` | **Validación Transporte** | `getBandejaValidaTransp` | Aprobaciones y Validaciones | *Deprecado (Solo Legado)* | `0 perfiles` |
| `36` | **Consulta Bandeja Pre - Certifica** | `preAproMoCon` | Certificación y Liquidación | *Deprecado (Solo Legado)* | `0 perfiles` |
| `328` | **Seguimiento De Certificacion** | `repCertSla` | Certificación y Liquidación | **Operativo (Activo)** | `2 perfiles` |
| `435` | **Cambiar numero certificacion** | `mantenimiento_general/cambiar_numero_certificacion` | Certificación y Liquidación | **Operativo (Activo)** | `1 perfiles` |
| `REF-509` | **Bandeja Certificación** | `getBandejaCertificacionTransp` | Certificación y Liquidación | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-510` | **Bandeja Certificación MO** | `banCerMO` | Certificación y Liquidación | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-517` | **Bandeja Pre - Certificación II** | `preAproMo2` | Certificación y Liquidación | **Operativo (Activo)** | `1 perfiles` |
| `REF-564` | **Form. Certificado** | `obtFormularioCertificado` | Certificación y Liquidación | **Operativo (Activo)** | `1 perfiles` |
| `REF-567` | **Form. En Certificacion** | `obtFormularioEnCertificacion` | Certificación y Liquidación | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-609` | **Reporte Certificación CV** | `repoCerti` | Certificación y Liquidación | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-610` | **Reporte Detalle Pre-certificacion CV** | `preCertiCVDet` | Certificación y Liquidación | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-614` | **Reporte Pre - Certificacion CV** | `preCertiCV` | Certificación y Liquidación | *Deprecado (Solo Legado)* | `0 perfiles` |
| `114` | **Registro de Cotizacion RED** | `reCoti` | Cotizaciones y SISEGO | **Operativo (Activo)** | `15 perfiles` |
| `115` | **Validar Cotizacion RED** | `valCoti` | Cotizaciones y SISEGO | **Operativo (Activo)** | `16 perfiles` |
| `182` | **Bandeja Cotización Sisegos** | `getBandejaCotizacionIndividual` | Cotizaciones y SISEGO | **Operativo (Activo)** | `7 perfiles` |
| `185` | **Consultar Cotización Sisegos** | `getConsultaCotizacionInd` | Cotizaciones y SISEGO | **Operativo (Activo)** | `9 perfiles` |
| `187` | **Bandeja Validación Cotización Sisegos** | `getBandejaValidCotizacion` | Cotizaciones y SISEGO | **Operativo (Activo)** | `7 perfiles` |
| `258` | **Diagnostico Pep Sisegos** | `banPepSise` | Cotizaciones y SISEGO | **Operativo (Activo)** | `3 perfiles` |
| `295` | **Bandeja Espera Cotizacion** | `getBandejaEspera` | Cotizaciones y SISEGO | **Operativo (Activo)** | `3 perfiles` |
| `323` | **Reporte Robot Cotización** | `getReporteRobot` | Cotizaciones y SISEGO | **Operativo (Activo)** | `5 perfiles` |
| `420` | **Validar Cotización Mayorista** | `getValidarCotizacionPex` | Cotizaciones y SISEGO | **Operativo (Activo)** | `7 perfiles` |
| `432` | **Consulta Cotizacion RED** | `bandejaCotizacionRed` | Cotizaciones y SISEGO | **Operativo (Activo)** | `9 perfiles` |
| `448` | **Registro Masivo Cot. CV** | `CV/Cotizaciones/masivo` | Cotizaciones y SISEGO | **Operativo (Activo)** | `5 perfiles` |
| `REF-549` | **Cotización Transporte** | `getCotizacionTransporte` | Cotizaciones y SISEGO | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-550` | **Creación PO Cotización** | `getPoRegistroCotizacion` | Cotizaciones y SISEGO | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-560` | **Evaluacion PEP SISEGO** | `sisegoEvaluar` | Cotizaciones y SISEGO | **Operativo (Activo)** | `1 perfiles` |
| `220` | **Incident Board** | `support_channel` | Dashboards y Monitoreo | **Operativo (Activo)** | `46 perfiles` |
| `392` | **SP Board** | `getTeamBoard` | Dashboards y Monitoreo | **Operativo (Activo)** | `1 perfiles` |
| `410` | **Dashboard Control de Obras** | `getDashBoardSituacion` | Dashboards y Monitoreo | **Operativo (Activo)** | `3 perfiles` |
| `414` | **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas | **Operativo (Activo)** | `35 perfiles` |
| `415` | **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas | **Operativo (Activo)** | `34 perfiles` |
| `REF-511` | **Bandeja Descarga Actas OC** | `getDescargaActasOcMasiva` | Firmas Digitales y Actas | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-513` | **Bandeja Firma Digital** | `getBandejaFirmaDigitalMO` | Firmas Digitales y Actas | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-553` | **Dashboard Firmas Digitales** | `getDashFirmasDigitales` | Firmas Digitales y Actas | *Deprecado (Solo Legado)* | `0 perfiles` |
| `13` | **Consulta** | `consulta` | Gestión de Obras e Itemplan | **Operativo (Activo)** | `2 perfiles` |
| `28` | **Extractor** | `extrac` | Gestión de Obras e Itemplan | **Operativo (Activo)** | `28 perfiles` |
| `29` | **Detalle de Obra** | `detalleObra` | Gestión de Obras e Itemplan | **Operativo (Activo)** | `1 perfiles` |
| `154` | **Editar Fecha Inicio de Obra** | `banNoFI` | Gestión de Obras e Itemplan | *Deprecado (Solo Legado)* | `0 perfiles` |
| `200` | **Registro Itemplan** | `pqt_regindpo` | Gestión de Obras e Itemplan | **Operativo (Activo)** | `15 perfiles` |
| `201` | **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan | **Operativo (Activo)** | `48 perfiles` |
| `255` | **Obras Deuda B2B** | `getControlPreMo` | Gestión de Obras e Itemplan | **Operativo (Activo)** | `1 perfiles` |
| `259` | **Obras Nuevas** | `banConPre` | Gestión de Obras e Itemplan | **Operativo (Activo)** | `5 perfiles` |
| `267` | **Actualizacion Itemplan Fase** | `editPOlite2` | Gestión de Obras e Itemplan | *Deprecado (Solo Legado)* | `0 perfiles` |
| `271` | **Consulta de Evidencias** | `mConsultaZip` | Gestión de Obras e Itemplan | **Operativo (Activo)** | `7 perfiles` |
| `275` | **Consulta Obras Nuevas** | `consBanje` | Gestión de Obras e Itemplan | **Operativo (Activo)** | `5 perfiles` |
| `320` | **Registro Itemplan Masivo CV** | `getRegCvMasivo` | Gestión de Obras e Itemplan | **Operativo (Activo)** | `5 perfiles` |
| `322` | **Generar Reporte estatus de Obra** | `repCertOL` | Gestión de Obras e Itemplan | **Operativo (Activo)** | `1 perfiles` |
| `405` | **Registro Itemplan O&M** | `getRegistrarItemOim` | Gestión de Obras e Itemplan | **Operativo (Activo)** | `7 perfiles` |
| `REF-541` | **Consulta ItemPlan Postes** | `consultaIPPoste` | Gestión de Obras e Itemplan | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-543` | **Consulta Itemplan Pan.** | `getPanConsulta` | Gestión de Obras e Itemplan | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-545` | **Consulta Obras Deuda B2B** | `banPrepMo` | Gestión de Obras e Itemplan | **Operativo (Activo)** | `1 perfiles` |
| `REF-561` | **Extractor Mantenimiento** | `getExtractorMantenimiento` | Gestión de Obras e Itemplan | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-562` | **Extractor Pan.** | `getExtractorPan` | Gestión de Obras e Itemplan | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-563` | **Extractor Postes** | `extractorPoste` | Gestión de Obras e Itemplan | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-569` | **Form. En Obra** | `obtFormularioEnObra` | Gestión de Obras e Itemplan | **Operativo (Activo)** | `1 perfiles` |
| `REF-596` | **Registro ItemPlan Postes** | `regIPPostes` | Gestión de Obras e Itemplan | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-597` | **Registro Itemplan (Sin Rest. Zona)** | `pqt_regindpo?zona=true` | Gestión de Obras e Itemplan | **Operativo (Activo)** | `8 perfiles` |
| `REF-599` | **Registro Itemplan O&M (Sin Rest. Zona)** | `getRegistrarItemOim?zona=true` | Gestión de Obras e Itemplan | **Operativo (Activo)** | `7 perfiles` |
| `REF-601` | **Registro Itemplan Pan.** | `getRegItemHijoExt` | Gestión de Obras e Itemplan | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-602` | **Registro Itemplan Transporte** | `regItemTransporte` | Gestión de Obras e Itemplan | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-606` | **Registro de Itemplan - Movil** | `regIPMov` | Gestión de Obras e Itemplan | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-615` | **Reversión Trunco En Obra** | `pqt_reversionTrunco` | Gestión de Obras e Itemplan | **Operativo (Activo)** | `4 perfiles` |
| `REF-508` | **Bandeja Cancelacion OS** | `getBanCanSiom` | Integración SIOM | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-519` | **Bandeja SIOM** | `getBandejaSiom` | Integración SIOM | **Operativo (Activo)** | `1 perfiles` |
| `REF-522` | **Bandeja Solicitud Usuario SIOM** | `getBandejaSolicitudU` | Integración SIOM | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-538` | **Cargar Archivo OS SIOM** | `cargarOSSIOM` | Integración SIOM | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-586` | **Mantenimiento Motivo Siom** | `getMantenimientoMotivoSiom` | Integración SIOM | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-616` | **Solicitud Usuario SIOM** | `getFormSolicitudSiom` | Integración SIOM | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-620` | **Switch Envio SIOM** | `getSwitchSiom` | Integración SIOM | *Deprecado (Solo Legado)* | `0 perfiles` |
| `157` | **Entidad de Licencias** | `mantEntidad` | Licencias y Reembolsos | **Operativo (Activo)** | `1 perfiles` |
| `348` | **Reversión Licencia** | `pqt_reversionLic` | Licencias y Reembolsos | **Operativo (Activo)** | `5 perfiles` |
| `429` | **Motivos de Reembolso** | `Reembolso/Motivos` | Licencias y Reembolsos | **Operativo (Activo)** | `1 perfiles` |
| `REF-568` | **Form. En Licencia** | `obtFormularioEnLicencia` | Licencias y Reembolsos | **Operativo (Activo)** | `2 perfiles` |
| `21` | **Web Unificada** | `tranwu` | Mantenimiento y Configuración | *Deprecado (Solo Legado)* | `0 perfiles` |
| `26` | **Bandeja de Expediente** | `expediente` | Mantenimiento y Configuración | *Deprecado (Solo Legado)* | `0 perfiles` |
| `42` | **Gestionar PO** | `gestpo` | Mantenimiento y Configuración | *Deprecado (Solo Legado)* | `0 perfiles` |
| `43` | **Proyecto - Sub Proyecto** | `mproyecto` | Mantenimiento y Configuración | **Operativo (Activo)** | `2 perfiles` |
| `51` | **Area & Estación** | `EstacionArea` | Mantenimiento y Configuración | **Operativo (Activo)** | `1 perfiles` |
| `63` | **Bandeja Pdte Adjudicación** | `bAdju` | Mantenimiento y Configuración | *Deprecado (Solo Legado)* | `0 perfiles` |
| `64` | **Bandeja Pdte Ejecución** | `bEjec` | Mantenimiento y Configuración | *Deprecado (Solo Legado)* | `0 perfiles` |
| `81` | **Inspección CIO** | `banTerFT` | Mantenimiento y Configuración | *Deprecado (Solo Legado)* | `0 perfiles` |
| `95` | **Editar Estado PO** | `ediPOEstado` | Mantenimiento y Configuración | *Deprecado (Solo Legado)* | `0 perfiles` |
| `103` | **Bandeja PO Rechazadas** | `bandejaRechazados` | Mantenimiento y Configuración | **Operativo (Activo)** | `4 perfiles` |
| `129` | **Bandeja Atencion Solicitud** | `getBandejaAtencionSolicitud` | Mantenimiento y Configuración | **Operativo (Activo)** | `5 perfiles` |
| `133` | **Transferencia Sirope** | `upSirope` | Mantenimiento y Configuración | **Operativo (Activo)** | `1 perfiles` |
| `149` | **Bandeja Cancelación PO** | `cancelPO` | Mantenimiento y Configuración | **Operativo (Activo)** | `5 perfiles` |
| `151` | **Mantenimiento kit** | `getKitPlantaExterna` | Mantenimiento y Configuración | **Operativo (Activo)** | `6 perfiles` |
| `160` | **Partidas - PEX** | `mantPartidas` | Mantenimiento y Configuración | **Operativo (Activo)** | `4 perfiles` |
| `161` | **Proyecto Estación Partida** | `mantProyEstPart` | Mantenimiento y Configuración | **Operativo (Activo)** | `7 perfiles` |
| `179` | **Mantenimiento Jefatura** | `mantJefatura` | Mantenimiento y Configuración | **Operativo (Activo)** | `2 perfiles` |
| `197` | **Bienvenido** | `paquetizado` | Mantenimiento y Configuración | **Operativo (Activo)** | `37 perfiles` |
| `198` | **Proyecto - Sub Proyecto P** | `pqt_mproyecto` | Mantenimiento y Configuración | **Operativo (Activo)** | `9 perfiles` |
| `199` | **Central** | `pqt_mcentral` | Mantenimiento y Configuración | **Operativo (Activo)** | `1 perfiles` |
| `280` | **Actualizar Reportes OFF LINE** | `reloadAllReport` | Mantenimiento y Configuración | **Operativo (Activo)** | `1 perfiles` |
| `282` | **Cuentas OPEX** | `mConfigOpexItem` | Mantenimiento y Configuración | **Operativo (Activo)** | `7 perfiles` |
| `318` | **Cambiar EECC & Sub Proyecto** | `changeecmas` | Mantenimiento y Configuración | **Operativo (Activo)** | `6 perfiles` |
| `325` | **Evaluacion de Contratas** | `repoCoti` | Mantenimiento y Configuración | **Operativo (Activo)** | `2 perfiles` |
| `376` | **Configuración Pre-diseño** | `getPreDisenoDigitalMantenimiento` | Mantenimiento y Configuración | **Operativo (Activo)** | `1 perfiles` |
| `387` | **Reporte Trunco Promotor** | `repTruncoPromotor` | Mantenimiento y Configuración | **Operativo (Activo)** | `4 perfiles` |
| `394` | **Importacion De Templates** | `registrar_presupuestal` | Mantenimiento y Configuración | **Operativo (Activo)** | `1 perfiles` |
| `395` | **Pre-Diseño** | `getPruebaGoogleMaps` | Mantenimiento y Configuración | **Operativo (Activo)** | `3 perfiles` |
| `398` | **Registro Masivo Integral** | `getRegCvIntegralMasivo` | Mantenimiento y Configuración | **Operativo (Activo)** | `4 perfiles` |
| `418` | **Mant. Linea OPEX** | `getLineaOpex` | Mantenimiento y Configuración | **Operativo (Activo)** | `4 perfiles` |
| `427` | **SubProyecto** | `getMantSubProyecto` | Mantenimiento y Configuración | **Operativo (Activo)** | `8 perfiles` |
| `433` | **Mant. Linea Opex Proveedor** | `getMantLineaOpexProveedor` | Mantenimiento y Configuración | **Operativo (Activo)** | `1 perfiles` |
| `434` | **Contrato Marco** | `getMantContratoMarco` | Mantenimiento y Configuración | **Operativo (Activo)** | `1 perfiles` |
| `439` | **Mantenimiento Tipo Preciario** | `PqtPartidasPaquetizadasXEstacion/main` | Mantenimiento y Configuración | **Operativo (Activo)** | `1 perfiles` |
| `441` | **Mantenimiento Relacion por Partida Pqt** | `RelacionXPartidaPqt/main` | Mantenimiento y Configuración | **Operativo (Activo)** | `1 perfiles` |
| `442` | **Mantenimiento Rango UIP de partidas** | `PartidaXRangoUip/main` | Mantenimiento y Configuración | **Operativo (Activo)** | `1 perfiles` |
| `443` | **Mantenimiento de Rangos UIP Paquetizado** | `RangoUip/main` | Mantenimiento y Configuración | **Operativo (Activo)** | `1 perfiles` |
| `449` | **Analisis Economico** | `#!` | Mantenimiento y Configuración | **Operativo (Activo)** | `5 perfiles` |
| `449` | **Liquidar PO MO** | `#!` | Mantenimiento y Configuración | **Operativo (Activo)** | `1 perfiles` |
| `REF-501` | **Actualizacion Masiva XY** | `cargarCoordXY` | Mantenimiento y Configuración | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-502` | **Agenda CV** | `agendaEdi` | Mantenimiento y Configuración | **Operativo (Activo)** | `1 perfiles` |
| `REF-504` | **Asignacion de Responsable Modulo** | `pqt_asignacion_responsable_modulo` | Mantenimiento y Configuración | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-507` | **Bandeja CV Diseño** | `getBandejaDisenoCv` | Mantenimiento y Configuración | **Operativo (Activo)** | `1 perfiles` |
| `REF-512` | **Bandeja Devolucion CV** | `banDevCv` | Mantenimiento y Configuración | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-514` | **Bandeja Gestión CV** | `banEditCV` | Mantenimiento y Configuración | **Operativo (Activo)** | `1 perfiles` |
| `REF-518` | **Bandeja Resumen PO** | `getBandejaResumenPo` | Mantenimiento y Configuración | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-528` | **Bandeja de Exceso Itemfault** | `mControlExceso` | Mantenimiento y Configuración | **Operativo (Activo)** | `5 perfiles` |
| `REF-533` | **Búsqueda CV** | `getBusquedaCv` | Mantenimiento y Configuración | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-534` | **Cambio PO Diseño** | `getBandejaCambioPo` | Mantenimiento y Configuración | **Operativo (Activo)** | `2 perfiles` |
| `REF-535` | **Carga Cto - Robot** | `getCargaArchivoRobot` | Mantenimiento y Configuración | **Operativo (Activo)** | `3 perfiles` |
| `REF-537` | **Cargar Archivo CMS** | `cargarCMS` | Mantenimiento y Configuración | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-539` | **Cobertura CV** | `getRobotPanWebPo` | Mantenimiento y Configuración | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-548` | **Control de Opex** | `mConfigOpex` | Mantenimiento y Configuración | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-551` | **Creación PO Diseño Gráfico** | `getPoRegistroGrafico` | Mantenimiento y Configuración | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-552` | **Cuadro Mando Despliegue CV** | `reporteCV` | Mantenimiento y Configuración | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-556` | **Estatus CAPEX** | `reporte_toro` | Mantenimiento y Configuración | **Operativo (Activo)** | `4 perfiles` |
| `REF-565` | **Form. Diseño** | `obtFormularioDiseno` | Mantenimiento y Configuración | **Operativo (Activo)** | `1 perfiles` |
| `REF-571` | **Form. Pre Diseño** | `obtFormularioPreDiseno` | Mantenimiento y Configuración | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-573` | **Form. Terminado** | `obtFormularioTerminado` | Mantenimiento y Configuración | **Operativo (Activo)** | `1 perfiles` |
| `REF-577` | **Gestionar Hoja Gestion** | `gesHoGes` | Mantenimiento y Configuración | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-578` | **Gestionar Planificacion** | `getPlanificacionAdmin` | Mantenimiento y Configuración | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-580` | **Gestor de Avería** | `getGestionAveria` | Mantenimiento y Configuración | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-587` | **Mantenimiento de proveedores** | `Proveedores` | Mantenimiento y Configuración | **Operativo (Activo)** | `1 perfiles` |
| `REF-589` | **Pre-diseño digital CV** | `getDescargaRobotCv` | Mantenimiento y Configuración | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-590` | **Preciario 2020** | `mantPreciario` | Mantenimiento y Configuración | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-591` | **Preciario Bucle 2019** | `getPreciario2019` | Mantenimiento y Configuración | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-592` | **Registro CV** | `getBandejaRegCvNegocio` | Mantenimiento y Configuración | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-593` | **Registro Gráfico CV** | `regGrafCV` | Mantenimiento y Configuración | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-607` | **Regularización Evidencia** | `regularizarEvidenciaItemplan` | Mantenimiento y Configuración | **Operativo (Activo)** | `1 perfiles` |
| `REF-608` | **Reporte Cert. Promotor** | `repCertPromotor` | Mantenimiento y Configuración | **Operativo (Activo)** | `2 perfiles` |
| `153` | **Materiales** | `mantMaterial` | Materiales y Logística SAP | **Operativo (Activo)** | `3 perfiles` |
| `170` | **Mantenimiento Almacen** | `mantAlmacen` | Materiales y Logística SAP | **Operativo (Activo)** | `2 perfiles` |
| `279` | **Transferencias SAP V2** | `sapfiv2` | Materiales y Logística SAP | **Operativo (Activo)** | `2 perfiles` |
| `338` | **Cargar Archivo SAP Materiales PO** | `cargarSapMatPO` | Materiales y Logística SAP | **Operativo (Activo)** | `1 perfiles` |
| `339` | **Reporte MAT EECC Mensual** | `repxEECCMatSapPO` | Materiales y Logística SAP | **Operativo (Activo)** | `4 perfiles` |
| `REF-612` | **Reporte MAT - EECC** | `repMatSapPoEEECC` | Materiales y Logística SAP | **Operativo (Activo)** | `4 perfiles` |
| `REF-613` | **Reporte MAT - TDP** | `repMatSapPO` | Materiales y Logística SAP | **Operativo (Activo)** | `4 perfiles` |
| `265` | **Bandeja Cotizacion** | `consultaItemfaultCoti` | Obras Públicas e Itemplan Madre | **Operativo (Activo)** | `1 perfiles` |
| `284` | **Registro Itemplan OP** | `getRegItemOp` | Obras Públicas e Itemplan Madre | **Operativo (Activo)** | `7 perfiles` |
| `285` | **Bandeja de registro IP Madre** | `banIMadre` | Obras Públicas e Itemplan Madre | **Operativo (Activo)** | `7 perfiles` |
| `288` | **Bandeja Orden Compra IP Madre** | `ocItemplanMadre` | Obras Públicas e Itemplan Madre | **Operativo (Activo)** | `4 perfiles` |
| `292` | **Consulta Itemplan Madre** | `banIMadreCon` | Obras Públicas e Itemplan Madre | **Operativo (Activo)** | `6 perfiles` |
| `299` | **Bandeja Validacion de IP madre** | `banIMadreVali` | Obras Públicas e Itemplan Madre | **Operativo (Activo)** | `7 perfiles` |
| `300` | **Bandeja Observacion de IP madre** | `banIMadreObs` | Obras Públicas e Itemplan Madre | **Operativo (Activo)** | `4 perfiles` |
| `385` | **ItemplanMadre - PEP2** | `getBandejaItemMadrePep` | Obras Públicas e Itemplan Madre | **Operativo (Activo)** | `3 perfiles` |
| `408` | **Bandeja Quiebres Itemplan Madre** | `getQuiebresMadre` | Obras Públicas e Itemplan Madre | **Operativo (Activo)** | `5 perfiles` |
| `449` | **Gestion IP Madre** | `#!` | Obras Públicas e Itemplan Madre | **Operativo (Activo)** | `2 perfiles` |
| `REF-515` | **Bandeja ItemPlan Madre CV Integral** | `bandejaIPMCV` | Obras Públicas e Itemplan Madre | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-516` | **Bandeja Operación Item Madre Pan.** | `getBandejaOperacionItemMadrePan` | Obras Públicas e Itemplan Madre | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-521` | **Bandeja Solicitud OC Itemfault** | `ItemFaultOC` | Obras Públicas e Itemplan Madre | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-523` | **Bandeja Validación Itemfault** | `getBandejaValidacionItemfault` | Obras Públicas e Itemplan Madre | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-540` | **Consulta ItemFault** | `consultaItemfault` | Obras Públicas e Itemplan Madre | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-542` | **Consulta Itemplan Madre Pan.** | `getPanConsultaItemplanMadre` | Obras Públicas e Itemplan Madre | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-557` | **Estatus Obras Publicas** | `repOPxSubproy` | Obras Públicas e Itemplan Madre | **Operativo (Activo)** | `1 perfiles` |
| `REF-579` | **Gestión Orden de Compra Madre Pan.** | `getSolicitudOcItemMadreExt` | Obras Públicas e Itemplan Madre | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-594` | **Registro ItemFault** | `regItemfault` | Obras Públicas e Itemplan Madre | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-595` | **Registro ItemPlan Madre CV Integral** | `regIPMCVIntegral` | Obras Públicas e Itemplan Madre | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-598` | **Registro Itemplan Madre Pan.** | `getRegItemPlanMadreExterno` | Obras Públicas e Itemplan Madre | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-600` | **Registro Itemplan OP (Sin Rest. Zona)** | `getRegItemOp?zona=true` | Obras Públicas e Itemplan Madre | **Operativo (Activo)** | `3 perfiles` |
| `REF-605` | **Registro de Avería** | `getPreRegItemfault` | Obras Públicas e Itemplan Madre | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-621` | **Usuarios ItemFault** | `gestUsuItemfault` | Obras Públicas e Itemplan Madre | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-624` | **Validación Itemplan Madre Pan.** | `getBandejaValidacionItemMadrePan` | Obras Públicas e Itemplan Madre | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-627` | **Validación de Avería** | `getValidaPreRegItemfault` | Obras Públicas e Itemplan Madre | *Deprecado (Solo Legado)* | `0 perfiles` |
| `59` | **Bandeja Aprobación - PIN** | `aprobInterna` | Planta Interna (PIN) | **Operativo (Activo)** | `14 perfiles` |
| `65` | **Bandeja Pendiente PIN** | `bandPendientes` | Planta Interna (PIN) | **Operativo (Activo)** | `5 perfiles` |
| `92` | **Registro Obra PIN** | `regindPI` | Planta Interna (PIN) | **Operativo (Activo)** | `16 perfiles` |
| `96` | **Bandeja Cotización PIN** | `bandejaCotizacion` | Planta Interna (PIN) | **Operativo (Activo)** | `9 perfiles` |
| `99` | **Bandeja Validación PIN** | `bandejaValidacion` | Planta Interna (PIN) | **Operativo (Activo)** | `10 perfiles` |
| `105` | **Reporte Certificación PIN** | `bandejaCertificacion` | Planta Interna (PIN) | **Operativo (Activo)** | `2 perfiles` |
| `111` | **Partidas - PIN** | `regActSubPI` | Planta Interna (PIN) | **Operativo (Activo)** | `6 perfiles` |
| `142` | **Reporte Detalle Certificación PIN** | `getReportePI` | Planta Interna (PIN) | **Operativo (Activo)** | `2 perfiles` |
| `297` | **Subproyecto Estación Partida PIN** | `mantPartSubProy` | Planta Interna (PIN) | **Operativo (Activo)** | `7 perfiles` |
| `329` | **Cotización PIN - SISEGO** | `getCotizacionPinSisego` | Planta Interna (PIN) | **Operativo (Activo)** | `7 perfiles` |
| `REF-554` | **Detalle Certificación PIN** | `banPiCer` | Planta Interna (PIN) | **Operativo (Activo)** | `1 perfiles` |
| `REF-581` | **Librería Detalle PIN** | `detallePI` | Planta Interna (PIN) | **Operativo (Activo)** | `1 perfiles` |
| `REF-582` | **Librería Editar PIN** | `editPtrPI` | Planta Interna (PIN) | **Operativo (Activo)** | `1 perfiles` |
| `REF-583` | **Librería Registro PTR** | `plantaInterna` | Planta Interna (PIN) | **Operativo (Activo)** | `1 perfiles` |
| `REF-604` | **Registro Obra PIN (Sin Rest. Zona)** | `regindPI?zona=true` | Planta Interna (PIN) | **Operativo (Activo)** | `9 perfiles` |
| `25` | **Subproyecto, Pep, Grafo** | `mspg` | Presupuesto y FinOps (PEP) | **Operativo (Activo)** | `14 perfiles` |
| `74` | **Listar PEPS** | `listar_pep` | Presupuesto y FinOps (PEP) | **Operativo (Activo)** | `18 perfiles` |
| `224` | **Presupuesto - Proyecto** | `getBoPep` | Presupuesto y FinOps (PEP) | **Operativo (Activo)** | `19 perfiles` |
| `303` | **PEP disponibles** | `mPepOrigen` | Presupuesto y FinOps (PEP) | **Operativo (Activo)** | `11 perfiles` |
| `393` | **Ejecucion Presupuestal** | `dashboard_presupuestal` | Presupuesto y FinOps (PEP) | **Operativo (Activo)** | `1 perfiles` |
| `REF-558` | **Estatus Presupuesto** | `estatusP` | Presupuesto y FinOps (PEP) | **Operativo (Activo)** | `2 perfiles` |
| `REF-585` | **Listar PEPS Moviles** | `mMovilesPep` | Presupuesto y FinOps (PEP) | **Operativo (Activo)** | `1 perfiles` |
| `REF-588` | **PEPS Moviles Proyecto** | `mMovilesPepProyecto` | Presupuesto y FinOps (PEP) | *Deprecado (Solo Legado)* | `0 perfiles` |
| `389` | **Bandeja Quiebres Capex** | `getBandejaPresuOCCapex` | Quiebres Presupuestales | **Operativo (Activo)** | `16 perfiles` |
| `404` | **Bandeja Quiebres Opex** | `getBandejaQuiebreOpex` | Quiebres Presupuestales | **Operativo (Activo)** | `14 perfiles` |
| `436` | **Motivos Quiebre - Robot** | `Quiebres/Catalog` | Quiebres Presupuestales | **Operativo (Activo)** | `1 perfiles` |
| `437` | **Motivos Quiebre - No Robot** | `Quiebres/CatalogNoBot` | Quiebres Presupuestales | **Operativo (Activo)** | `1 perfiles` |
| `34` | **Usuarios** | `mUsuario` | Seguridad, Usuarios y Auditoría | **Operativo (Activo)** | `1 perfiles` |
| `62` | **Perfil - Acceso** | `mpermiperfil` | Seguridad, Usuarios y Auditoría | **Operativo (Activo)** | `1 perfiles` |
| `252` | **Control De Tramas** | `getControlTramas` | Seguridad, Usuarios y Auditoría | **Operativo (Activo)** | `2 perfiles` |
| `431` | **Administracion de usuarios** | `getAdmUsuario` | Seguridad, Usuarios y Auditoría | **Operativo (Activo)** | `2 perfiles` |
| `REF-544` | **Consulta Log SubProyecto** | `getLogSubProyecto` | Seguridad, Usuarios y Auditoría | **Operativo (Activo)** | `1 perfiles` |
| `REF-546` | **Consulta Solicitud Usuario** | `getConsultaSolUsuario` | Seguridad, Usuarios y Auditoría | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-547` | **Control Solicitud Usuario** | `getControlSolicitudUsuario` | Seguridad, Usuarios y Auditoría | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-574` | **Gestion Modulos** | `pqt_gestion_modulo` | Seguridad, Usuarios y Auditoría | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-576` | **Gestion Tipo de Observaciones** | `pqt_gestion_tipo_incidencias` | Seguridad, Usuarios y Auditoría | *Deprecado (Solo Legado)* | `0 perfiles` |
| `125` | **Solicitud Gestión VR** | `getSolicitudVR` | Vales de Reserva (VR) | **Operativo (Activo)** | `15 perfiles` |
| `128` | **Bandeja Solicitud VR** | `getBandejaSolicitudVr` | Vales de Reserva (VR) | **Operativo (Activo)** | `15 perfiles` |
| `397` | **Dashboard Gestion VR** | `getDashboardValeReserva` | Vales de Reserva (VR) | **Operativo (Activo)** | `1 perfiles` |
| `REF-527` | **Bandeja de Atención de Solicitud VR** | `getBandejaAtenSolVrPan` | Vales de Reserva (VR) | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-555` | **Editar Vale Reserva PO** | `editVRPO` | Vales de Reserva (VR) | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-559` | **Estatus VR CV** | `reporteVR` | Vales de Reserva (VR) | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-618` | **Solicitud de VR** | `getSolicitudVRPan` | Vales de Reserva (VR) | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-619` | **Solicitud de VR** | `solicitudVR` | Vales de Reserva (VR) | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-622` | **VR-CV Integral** | `regVREECC` | Vales de Reserva (VR) | *Deprecado (Solo Legado)* | `0 perfiles` |
| `256` | **Bandeja Orden Compra CAPEX** | `createOC` | Órdenes de Compra (OC) | **Operativo (Activo)** | `6 perfiles` |
| `283` | **Bandeja Orden Compra OPEX** | `mCreacionOCItemplan` | Órdenes de Compra (OC) | **Operativo (Activo)** | `6 perfiles` |
| `301` | **Atencion Masiva de Orden Compra CAPEX - OPEX** | `upMasiOcMen` | Órdenes de Compra (OC) | **Operativo (Activo)** | `3 perfiles` |
| `307` | **Gestion Masiva de Orden Compra CAPEX** | `upMasiCreOcMen` | Órdenes de Compra (OC) | **Operativo (Activo)** | `6 perfiles` |
| `326` | **Gestion de OC Opex - Clientes Externos** | `regCASolOpex` | Órdenes de Compra (OC) | **Operativo (Activo)** | `4 perfiles` |
| `396` | **Dashboard Gestion OC** | `getDashboardVarios` | Órdenes de Compra (OC) | **Operativo (Activo)** | `1 perfiles` |
| `401` | **Bandeja Orden Compra Reembolso** | `getBandejaOCReembolso` | Órdenes de Compra (OC) | **Operativo (Activo)** | `3 perfiles` |
| `406` | **Bandeja de Habilitacion Presupuestal** | `banSolHabPre` | Órdenes de Compra (OC) | **Operativo (Activo)** | `8 perfiles` |
| `417` | **Carga Archivo Trazabilidad OC** | `getMasiveTrazabilidadRPA` | Órdenes de Compra (OC) | **Operativo (Activo)** | `1 perfiles` |
| `438` | **Porcentaje de OC** | `Porcentaje/main` | Órdenes de Compra (OC) | **Operativo (Activo)** | `1 perfiles` |
| `REF-505` | **Atención Masiva de Solicitud de Creación** | `updMasivoSolOcCreaPan` | Órdenes de Compra (OC) | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-520` | **Bandeja Solicitud OC** | `getBandejaSolOcTransp` | Órdenes de Compra (OC) | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-529` | **Bandeja de Obras Validadas Sin OC** | `getBaValPqt` | Órdenes de Compra (OC) | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-530` | **Bandeja de Orden Compra - Movil** | `getSolicitudOcMovil` | Órdenes de Compra (OC) | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-536` | **Carga de Archivo SAP de OC** | `cargaArchivoSapOC` | Órdenes de Compra (OC) | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-575` | **Gestion Orden Compra Hijo Pan.** | `getBanSolCertPanHijo` | Órdenes de Compra (OC) | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-603` | **Registro Masivo Sol. Oc Pan.** | `getMenuRegMasivoSolOcMasivo` | Órdenes de Compra (OC) | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-611` | **Reporte Gestion OC** | `reporteSub` | Órdenes de Compra (OC) | *Deprecado (Solo Legado)* | `0 perfiles` |
| `REF-617` | **Solicitud de Creación OC Masivo** | `regMasivoSolOcCreaPan` | Órdenes de Compra (OC) | *Deprecado (Solo Legado)* | `0 perfiles` |

---

## 🛡️ 3. Matriz de Permisos por Perfil Activo (Roles Modernos AWS HubLean)

A continuación se desglosan en detalle los **59 perfiles activos en producción**, agrupados por macro-familias funcionales, especificando exactamente las rutas y módulos a los que cada rol tiene autorización de acceso.

### 1. Familia Despliegue Red Fija y Móvil

#### 🔹 `104` - `DESPLIEGUE_APAGADOS_GESTOR` (21 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Bandeja Validacion de Obras** | `baVaPoPqt` | Aprobaciones y Validaciones |
| **Bandeja Espera Cotizacion** | `getBandejaEspera` | Cotizaciones y SISEGO |
| **Consulta Cotizacion RED** | `bandejaCotizacionRed` | Cotizaciones y SISEGO |
| **Registro de Cotizacion RED** | `reCoti` | Cotizaciones y SISEGO |
| **Validar Cotizacion RED** | `valCoti` | Cotizaciones y SISEGO |
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas |
| **Extractor** | `extrac` | Gestión de Obras e Itemplan |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |
| **Registro Itemplan** | `pqt_regindpo` | Gestión de Obras e Itemplan |
| **Registro Itemplan (Sin Rest. Zona)** | `pqt_regindpo?zona=true` | Gestión de Obras e Itemplan |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |
| **Registro Obra PIN** | `regindPI` | Planta Interna (PIN) |
| **Registro Obra PIN (Sin Rest. Zona)** | `regindPI?zona=true` | Planta Interna (PIN) |
| **PEP disponibles** | `mPepOrigen` | Presupuesto y FinOps (PEP) |
| **Presupuesto - Proyecto** | `getBoPep` | Presupuesto y FinOps (PEP) |
| **Bandeja Quiebres Capex** | `getBandejaPresuOCCapex` | Quiebres Presupuestales |
| **Bandeja Quiebres Opex** | `getBandejaQuiebreOpex` | Quiebres Presupuestales |
| **Bandeja Solicitud VR** | `getBandejaSolicitudVr` | Vales de Reserva (VR) |
| **Solicitud Gestión VR** | `getSolicitudVR` | Vales de Reserva (VR) |

#### 🔹 `117` - `DESPLIEGUE_APAGADOS_JEFE` (6 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas |
| **Extractor** | `extrac` | Gestión de Obras e Itemplan |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |

#### 🔹 `105` - `DESPLIEGUE_ENERGIA_GESTOR` (7 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |
| **SubProyecto** | `getMantSubProyecto` | Mantenimiento y Configuración |
| **Bandeja Quiebres Capex** | `getBandejaPresuOCCapex` | Quiebres Presupuestales |
| **Bandeja Solicitud VR** | `getBandejaSolicitudVr` | Vales de Reserva (VR) |
| **Solicitud Gestión VR** | `getSolicitudVR` | Vales de Reserva (VR) |

#### 🔹 `118` - `DESPLIEGUE_ENERGIA_JEFE` (6 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas |
| **Extractor** | `extrac` | Gestión de Obras e Itemplan |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |

#### 🔹 `107` - `DESPLIEGUE_ENERGIA_CONTRATAS` (5 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas |
| **Consulta** | `consulta` | Gestión de Obras e Itemplan |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |

#### 🔹 `139` - `DESPLIEGUE_ENERGIA_CONTRATAS_JEFE` (4 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |

#### 🔹 `108` - `DESPLIEGUE_MOVIL_GESTOR` (7 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Extractor** | `extrac` | Gestión de Obras e Itemplan |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |
| **Bandeja Quiebres Capex** | `getBandejaPresuOCCapex` | Quiebres Presupuestales |
| **Bandeja Quiebres Opex** | `getBandejaQuiebreOpex` | Quiebres Presupuestales |
| **Bandeja Solicitud VR** | `getBandejaSolicitudVr` | Vales de Reserva (VR) |
| **Solicitud Gestión VR** | `getSolicitudVR` | Vales de Reserva (VR) |

#### 🔹 `133` - `DESPLIEGUE_MOVIL_JEFE` (3 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas |

#### 🔹 `109` - `DESPLIEGUE_MOVIL_CONTRATAS` (5 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas |
| **Registro Itemplan** | `pqt_regindpo` | Gestión de Obras e Itemplan |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |

#### 🔹 `140` - `DESPLIEGUE_MOVIL_CONTRATAS_JEFE` (4 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |

#### 🔹 `160` - `DESPLIEGUE_MOVIL_CONTRATAS_REGEVI` (5 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas |
| **Registro Itemplan** | `pqt_regindpo` | Gestión de Obras e Itemplan |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |

#### 🔹 `110` - `DESPLIEGUE_REDES_GESTOR` (26 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Validar Cotizacion RED** | `valCoti` | Cotizaciones y SISEGO |
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Extractor** | `extrac` | Gestión de Obras e Itemplan |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |
| **Bandeja PO Rechazadas** | `bandejaRechazados` | Mantenimiento y Configuración |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |
| **Cuentas OPEX** | `mConfigOpexItem` | Mantenimiento y Configuración |
| **Estatus CAPEX** | `reporte_toro` | Mantenimiento y Configuración |
| **Mant. Linea OPEX** | `getLineaOpex` | Mantenimiento y Configuración |
| **Bandeja Aprobación - PIN** | `aprobInterna` | Planta Interna (PIN) |
| **Bandeja Cotización PIN** | `bandejaCotizacion` | Planta Interna (PIN) |
| **Bandeja Pendiente PIN** | `bandPendientes` | Planta Interna (PIN) |
| **Bandeja Validación PIN** | `bandejaValidacion` | Planta Interna (PIN) |
| **Cotización PIN - SISEGO** | `getCotizacionPinSisego` | Planta Interna (PIN) |
| **Partidas - PIN** | `regActSubPI` | Planta Interna (PIN) |
| **Registro Obra PIN** | `regindPI` | Planta Interna (PIN) |
| **Registro Obra PIN (Sin Rest. Zona)** | `regindPI?zona=true` | Planta Interna (PIN) |
| **Subproyecto Estación Partida PIN** | `mantPartSubProy` | Planta Interna (PIN) |
| **Presupuesto - Proyecto** | `getBoPep` | Presupuesto y FinOps (PEP) |
| **Subproyecto, Pep, Grafo** | `mspg` | Presupuesto y FinOps (PEP) |
| **Bandeja Quiebres Capex** | `getBandejaPresuOCCapex` | Quiebres Presupuestales |
| **Bandeja Quiebres Opex** | `getBandejaQuiebreOpex` | Quiebres Presupuestales |
| **Bandeja Solicitud VR** | `getBandejaSolicitudVr` | Vales de Reserva (VR) |
| **Solicitud Gestión VR** | `getSolicitudVR` | Vales de Reserva (VR) |
| **Bandeja Orden Compra CAPEX** | `createOC` | Órdenes de Compra (OC) |
| **Bandeja Orden Compra OPEX** | `mCreacionOCItemplan` | Órdenes de Compra (OC) |

#### 🔹 `119` - `DESPLIEGUE_REDES_JEFE` (29 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas |
| **Extractor** | `extrac` | Gestión de Obras e Itemplan |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |
| **Bandeja PO Rechazadas** | `bandejaRechazados` | Mantenimiento y Configuración |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |
| **Cuentas OPEX** | `mConfigOpexItem` | Mantenimiento y Configuración |
| **Estatus CAPEX** | `reporte_toro` | Mantenimiento y Configuración |
| **Mant. Linea OPEX** | `getLineaOpex` | Mantenimiento y Configuración |
| **Proyecto - Sub Proyecto** | `mproyecto` | Mantenimiento y Configuración |
| **Proyecto Estación Partida** | `mantProyEstPart` | Mantenimiento y Configuración |
| **SubProyecto** | `getMantSubProyecto` | Mantenimiento y Configuración |
| **Materiales** | `mantMaterial` | Materiales y Logística SAP |
| **Bandeja Aprobación - PIN** | `aprobInterna` | Planta Interna (PIN) |
| **Bandeja Cotización PIN** | `bandejaCotizacion` | Planta Interna (PIN) |
| **Bandeja Pendiente PIN** | `bandPendientes` | Planta Interna (PIN) |
| **Bandeja Validación PIN** | `bandejaValidacion` | Planta Interna (PIN) |
| **Cotización PIN - SISEGO** | `getCotizacionPinSisego` | Planta Interna (PIN) |
| **Partidas - PIN** | `regActSubPI` | Planta Interna (PIN) |
| **Registro Obra PIN** | `regindPI` | Planta Interna (PIN) |
| **Registro Obra PIN (Sin Rest. Zona)** | `regindPI?zona=true` | Planta Interna (PIN) |
| **Subproyecto Estación Partida PIN** | `mantPartSubProy` | Planta Interna (PIN) |
| **Presupuesto - Proyecto** | `getBoPep` | Presupuesto y FinOps (PEP) |
| **Subproyecto, Pep, Grafo** | `mspg` | Presupuesto y FinOps (PEP) |
| **Bandeja Quiebres Capex** | `getBandejaPresuOCCapex` | Quiebres Presupuestales |
| **Bandeja Quiebres Opex** | `getBandejaQuiebreOpex` | Quiebres Presupuestales |
| **Bandeja Orden Compra CAPEX** | `createOC` | Órdenes de Compra (OC) |
| **Bandeja Orden Compra OPEX** | `mCreacionOCItemplan` | Órdenes de Compra (OC) |

#### 🔹 `136` - `DESPLIEGUE_REDES_CONTRATAS` (5 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas |
| **Registro Itemplan** | `pqt_regindpo` | Gestión de Obras e Itemplan |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |

#### 🔹 `141` - `DESPLIEGUE_REDES_CONTRATAS_JEFE` (4 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |

#### 🔹 `120` - `DESPLIEGUE_GERENTE` (4 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |

#### 🔹 `153` - `REDES_GESTOR` (2 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas |

### 2. Familia Territorio e Ingeniería PEX

#### 🔹 `130` - `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (10 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Extractor** | `extrac` | Gestión de Obras e Itemplan |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |
| **Bandeja Validacion de IP madre** | `banIMadreVali` | Obras Públicas e Itemplan Madre |
| **Bandeja de registro IP Madre** | `banIMadre` | Obras Públicas e Itemplan Madre |
| **Registro Itemplan OP** | `getRegItemOp` | Obras Públicas e Itemplan Madre |
| **Solicitud Gestión VR** | `getSolicitudVR` | Vales de Reserva (VR) |
| **Bandeja de Habilitacion Presupuestal** | `banSolHabPre` | Órdenes de Compra (OC) |
| **Gestion Masiva de Orden Compra CAPEX** | `upMasiCreOcMen` | Órdenes de Compra (OC) |

#### 🔹 `131` - `TERRITORIO_INGENIERIA_SISEGOS_GESTOR` (12 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Bandeja Cotización Sisegos** | `getBandejaCotizacionIndividual` | Cotizaciones y SISEGO |
| **Bandeja Validación Cotización Sisegos** | `getBandejaValidCotizacion` | Cotizaciones y SISEGO |
| **Consulta Cotizacion RED** | `bandejaCotizacionRed` | Cotizaciones y SISEGO |
| **Consultar Cotización Sisegos** | `getConsultaCotizacionInd` | Cotizaciones y SISEGO |
| **Validar Cotizacion RED** | `valCoti` | Cotizaciones y SISEGO |
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Extractor** | `extrac` | Gestión de Obras e Itemplan |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |
| **Bandeja de Exceso Itemfault** | `mControlExceso` | Mantenimiento y Configuración |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |
| **Listar PEPS** | `listar_pep` | Presupuesto y FinOps (PEP) |
| **Bandeja Solicitud VR** | `getBandejaSolicitudVr` | Vales de Reserva (VR) |

#### 🔹 `129` - `TERRITORIO_INGENIERIA_VERTICAL_GESTOR` (10 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Bandeja Validacion de Obras** | `baVaPoPqt` | Aprobaciones y Validaciones |
| **Registro Masivo Cot. CV** | `CV/Cotizaciones/masivo` | Cotizaciones y SISEGO |
| **Validar Cotizacion RED** | `valCoti` | Cotizaciones y SISEGO |
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Extractor** | `extrac` | Gestión de Obras e Itemplan |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |
| **Registro Itemplan Masivo CV** | `getRegCvMasivo` | Gestión de Obras e Itemplan |
| **Bandeja Quiebres Opex** | `getBandejaQuiebreOpex` | Quiebres Presupuestales |
| **Bandeja Solicitud VR** | `getBandejaSolicitudVr` | Vales de Reserva (VR) |
| **Solicitud Gestión VR** | `getSolicitudVR` | Vales de Reserva (VR) |

#### 🔹 `144` - `TERRITORIO_INGENIERIA_PIN_GESTOR` (10 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Registro de Cotizacion RED** | `reCoti` | Cotizaciones y SISEGO |
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Extractor** | `extrac` | Gestión de Obras e Itemplan |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |
| **Registro Itemplan** | `pqt_regindpo` | Gestión de Obras e Itemplan |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |
| **Bandeja Aprobación - PIN** | `aprobInterna` | Planta Interna (PIN) |
| **Bandeja Cotización PIN** | `bandejaCotizacion` | Planta Interna (PIN) |
| **Registro Obra PIN** | `regindPI` | Planta Interna (PIN) |
| **Presupuesto - Proyecto** | `getBoPep` | Presupuesto y FinOps (PEP) |

#### 🔹 `145` - `TERRITORIO_INGENIERIA_GESTOR` (65 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Bandeja Aprob** | `liqui` | Aprobaciones y Validaciones |
| **Bandeja Aprob (OPEX)** | `liquiOpex` | Aprobaciones y Validaciones |
| **Bandeja Pre Aprob** | `preAprob` | Aprobaciones y Validaciones |
| **Bandeja Validacion Diseño** | `preAprobdi` | Aprobaciones y Validaciones |
| **Bandeja Validacion de Obras** | `baVaPoPqt` | Aprobaciones y Validaciones |
| **Bandeja Validacion de Obras** | `baVaPoPqt` | Aprobaciones y Validaciones |
| **Validación Masiva Reembolsos** | `Reembolso/AtencionMasivaOC` | Aprobaciones y Validaciones |
| **Validación Reembolsos** | `getBandejaReembolsoLicencia` | Aprobaciones y Validaciones |
| **Bandeja Cotización Sisegos** | `getBandejaCotizacionIndividual` | Cotizaciones y SISEGO |
| **Bandeja Validación Cotización Sisegos** | `getBandejaValidCotizacion` | Cotizaciones y SISEGO |
| **Consulta Cotizacion RED** | `bandejaCotizacionRed` | Cotizaciones y SISEGO |
| **Consultar Cotización Sisegos** | `getConsultaCotizacionInd` | Cotizaciones y SISEGO |
| **Registro Masivo Cot. CV** | `CV/Cotizaciones/masivo` | Cotizaciones y SISEGO |
| **Registro de Cotizacion RED** | `reCoti` | Cotizaciones y SISEGO |
| **Reporte Robot Cotización** | `getReporteRobot` | Cotizaciones y SISEGO |
| **Validar Cotizacion RED** | `valCoti` | Cotizaciones y SISEGO |
| **Validar Cotización Mayorista** | `getValidarCotizacionPex` | Cotizaciones y SISEGO |
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas |
| **Consulta Obras Nuevas** | `consBanje` | Gestión de Obras e Itemplan |
| **Consulta de Evidencias** | `mConsultaZip` | Gestión de Obras e Itemplan |
| **Extractor** | `extrac` | Gestión de Obras e Itemplan |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |
| **Obras Nuevas** | `banConPre` | Gestión de Obras e Itemplan |
| **Registro Itemplan** | `pqt_regindpo` | Gestión de Obras e Itemplan |
| **Registro Itemplan (Sin Rest. Zona)** | `pqt_regindpo?zona=true` | Gestión de Obras e Itemplan |
| **Registro Itemplan Masivo CV** | `getRegCvMasivo` | Gestión de Obras e Itemplan |
| **Reversión Trunco En Obra** | `pqt_reversionTrunco` | Gestión de Obras e Itemplan |
| **Form. En Licencia** | `obtFormularioEnLicencia` | Licencias y Reembolsos |
| **Reversión Licencia** | `pqt_reversionLic` | Licencias y Reembolsos |
| **Analisis Economico** | `#!` | Mantenimiento y Configuración |
| **Bandeja Atencion Solicitud** | `getBandejaAtencionSolicitud` | Mantenimiento y Configuración |
| **Bandeja de Exceso Itemfault** | `mControlExceso` | Mantenimiento y Configuración |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |
| **Carga Cto - Robot** | `getCargaArchivoRobot` | Mantenimiento y Configuración |
| **Mantenimiento kit** | `getKitPlantaExterna` | Mantenimiento y Configuración |
| **Partidas - PEX** | `mantPartidas` | Mantenimiento y Configuración |
| **Proyecto Estación Partida** | `mantProyEstPart` | Mantenimiento y Configuración |
| **Registro Masivo Integral** | `getRegCvIntegralMasivo` | Mantenimiento y Configuración |
| **Reporte Cert. Promotor** | `repCertPromotor` | Mantenimiento y Configuración |
| **Reporte Trunco Promotor** | `repTruncoPromotor` | Mantenimiento y Configuración |
| **Reporte MAT - EECC** | `repMatSapPoEEECC` | Materiales y Logística SAP |
| **Reporte MAT - TDP** | `repMatSapPO` | Materiales y Logística SAP |
| **Reporte MAT EECC Mensual** | `repxEECCMatSapPO` | Materiales y Logística SAP |
| **Bandeja Validacion de IP madre** | `banIMadreVali` | Obras Públicas e Itemplan Madre |
| **Bandeja de registro IP Madre** | `banIMadre` | Obras Públicas e Itemplan Madre |
| **Consulta Itemplan Madre** | `banIMadreCon` | Obras Públicas e Itemplan Madre |
| **Gestion IP Madre** | `#!` | Obras Públicas e Itemplan Madre |
| **Registro Itemplan OP** | `getRegItemOp` | Obras Públicas e Itemplan Madre |
| **Bandeja Aprobación - PIN** | `aprobInterna` | Planta Interna (PIN) |
| **Bandeja Cotización PIN** | `bandejaCotizacion` | Planta Interna (PIN) |
| **Bandeja Validación PIN** | `bandejaValidacion` | Planta Interna (PIN) |
| **Cotización PIN - SISEGO** | `getCotizacionPinSisego` | Planta Interna (PIN) |
| **Partidas - PIN** | `regActSubPI` | Planta Interna (PIN) |
| **Registro Obra PIN** | `regindPI` | Planta Interna (PIN) |
| **Subproyecto Estación Partida PIN** | `mantPartSubProy` | Planta Interna (PIN) |
| **Listar PEPS** | `listar_pep` | Presupuesto y FinOps (PEP) |
| **Presupuesto - Proyecto** | `getBoPep` | Presupuesto y FinOps (PEP) |
| **Bandeja Quiebres Opex** | `getBandejaQuiebreOpex` | Quiebres Presupuestales |
| **Bandeja Solicitud VR** | `getBandejaSolicitudVr` | Vales de Reserva (VR) |
| **Solicitud Gestión VR** | `getSolicitudVR` | Vales de Reserva (VR) |
| **Bandeja Orden Compra Reembolso** | `getBandejaOCReembolso` | Órdenes de Compra (OC) |
| **Bandeja de Habilitacion Presupuestal** | `banSolHabPre` | Órdenes de Compra (OC) |
| **Gestion Masiva de Orden Compra CAPEX** | `upMasiCreOcMen` | Órdenes de Compra (OC) |

#### 🔹 `126` - `TERRITORIO_INGENIERIA_SOPORTE` (93 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Bandeja Aprob** | `liqui` | Aprobaciones y Validaciones |
| **Bandeja Aprob (OPEX)** | `liquiOpex` | Aprobaciones y Validaciones |
| **Bandeja Pre Aprob** | `preAprob` | Aprobaciones y Validaciones |
| **Bandeja Validacion Diseño** | `preAprobdi` | Aprobaciones y Validaciones |
| **Bandeja Validacion de Obras** | `baVaPoPqt` | Aprobaciones y Validaciones |
| **Bandeja Validacion de Obras** | `baVaPoPqt` | Aprobaciones y Validaciones |
| **Bandeja Validacion de Obras** | `baVaPoPqt` | Aprobaciones y Validaciones |
| **Validación Masiva Reembolsos** | `Reembolso/AtencionMasivaOC` | Aprobaciones y Validaciones |
| **Validación Reembolsos** | `getBandejaReembolsoLicencia` | Aprobaciones y Validaciones |
| **Bandeja Cotización Sisegos** | `getBandejaCotizacionIndividual` | Cotizaciones y SISEGO |
| **Bandeja Validación Cotización Sisegos** | `getBandejaValidCotizacion` | Cotizaciones y SISEGO |
| **Consulta Cotizacion RED** | `bandejaCotizacionRed` | Cotizaciones y SISEGO |
| **Consultar Cotización Sisegos** | `getConsultaCotizacionInd` | Cotizaciones y SISEGO |
| **Registro Masivo Cot. CV** | `CV/Cotizaciones/masivo` | Cotizaciones y SISEGO |
| **Registro de Cotizacion RED** | `reCoti` | Cotizaciones y SISEGO |
| **Registro de Cotizacion RED** | `reCoti` | Cotizaciones y SISEGO |
| **Registro de Cotizacion RED** | `reCoti` | Cotizaciones y SISEGO |
| **Reporte Robot Cotización** | `getReporteRobot` | Cotizaciones y SISEGO |
| **Validar Cotizacion RED** | `valCoti` | Cotizaciones y SISEGO |
| **Validar Cotizacion RED** | `valCoti` | Cotizaciones y SISEGO |
| **Validar Cotizacion RED** | `valCoti` | Cotizaciones y SISEGO |
| **Validar Cotización Mayorista** | `getValidarCotizacionPex` | Cotizaciones y SISEGO |
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas |
| **Consulta Obras Nuevas** | `consBanje` | Gestión de Obras e Itemplan |
| **Consulta de Evidencias** | `mConsultaZip` | Gestión de Obras e Itemplan |
| **Extractor** | `extrac` | Gestión de Obras e Itemplan |
| **Extractor** | `extrac` | Gestión de Obras e Itemplan |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |
| **Obras Nuevas** | `banConPre` | Gestión de Obras e Itemplan |
| **Registro Itemplan** | `pqt_regindpo` | Gestión de Obras e Itemplan |
| **Registro Itemplan** | `pqt_regindpo` | Gestión de Obras e Itemplan |
| **Registro Itemplan** | `pqt_regindpo` | Gestión de Obras e Itemplan |
| **Registro Itemplan (Sin Rest. Zona)** | `pqt_regindpo?zona=true` | Gestión de Obras e Itemplan |
| **Registro Itemplan (Sin Rest. Zona)** | `pqt_regindpo?zona=true` | Gestión de Obras e Itemplan |
| **Registro Itemplan Masivo CV** | `getRegCvMasivo` | Gestión de Obras e Itemplan |
| **Reversión Trunco En Obra** | `pqt_reversionTrunco` | Gestión de Obras e Itemplan |
| **Reversión Licencia** | `pqt_reversionLic` | Licencias y Reembolsos |
| **Analisis Economico** | `#!` | Mantenimiento y Configuración |
| **Bandeja Atencion Solicitud** | `getBandejaAtencionSolicitud` | Mantenimiento y Configuración |
| **Bandeja de Exceso Itemfault** | `mControlExceso` | Mantenimiento y Configuración |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |
| **Carga Cto - Robot** | `getCargaArchivoRobot` | Mantenimiento y Configuración |
| **Cuentas OPEX** | `mConfigOpexItem` | Mantenimiento y Configuración |
| **Mantenimiento kit** | `getKitPlantaExterna` | Mantenimiento y Configuración |
| **Partidas - PEX** | `mantPartidas` | Mantenimiento y Configuración |
| **Proyecto - Sub Proyecto P** | `pqt_mproyecto` | Mantenimiento y Configuración |
| **Proyecto Estación Partida** | `mantProyEstPart` | Mantenimiento y Configuración |
| **Proyecto Estación Partida** | `mantProyEstPart` | Mantenimiento y Configuración |
| **Registro Masivo Integral** | `getRegCvIntegralMasivo` | Mantenimiento y Configuración |
| **Reporte Cert. Promotor** | `repCertPromotor` | Mantenimiento y Configuración |
| **Reporte Trunco Promotor** | `repTruncoPromotor` | Mantenimiento y Configuración |
| **SubProyecto** | `getMantSubProyecto` | Mantenimiento y Configuración |
| **Reporte MAT - EECC** | `repMatSapPoEEECC` | Materiales y Logística SAP |
| **Reporte MAT - TDP** | `repMatSapPO` | Materiales y Logística SAP |
| **Reporte MAT EECC Mensual** | `repxEECCMatSapPO` | Materiales y Logística SAP |
| **Bandeja Quiebres Itemplan Madre** | `getQuiebresMadre` | Obras Públicas e Itemplan Madre |
| **Bandeja Validacion de IP madre** | `banIMadreVali` | Obras Públicas e Itemplan Madre |
| **Bandeja de registro IP Madre** | `banIMadre` | Obras Públicas e Itemplan Madre |
| **Consulta Itemplan Madre** | `banIMadreCon` | Obras Públicas e Itemplan Madre |
| **Gestion IP Madre** | `#!` | Obras Públicas e Itemplan Madre |
| **Registro Itemplan OP** | `getRegItemOp` | Obras Públicas e Itemplan Madre |
| **Bandeja Aprobación - PIN** | `aprobInterna` | Planta Interna (PIN) |
| **Bandeja Cotización PIN** | `bandejaCotizacion` | Planta Interna (PIN) |
| **Cotización PIN - SISEGO** | `getCotizacionPinSisego` | Planta Interna (PIN) |
| **Cotización PIN - SISEGO** | `getCotizacionPinSisego` | Planta Interna (PIN) |
| **Partidas - PIN** | `regActSubPI` | Planta Interna (PIN) |
| **Registro Obra PIN** | `regindPI` | Planta Interna (PIN) |
| **Registro Obra PIN** | `regindPI` | Planta Interna (PIN) |
| **Registro Obra PIN (Sin Rest. Zona)** | `regindPI?zona=true` | Planta Interna (PIN) |
| **Subproyecto Estación Partida PIN** | `mantPartSubProy` | Planta Interna (PIN) |
| **Subproyecto Estación Partida PIN** | `mantPartSubProy` | Planta Interna (PIN) |
| **Listar PEPS** | `listar_pep` | Presupuesto y FinOps (PEP) |
| **Listar PEPS** | `listar_pep` | Presupuesto y FinOps (PEP) |
| **PEP disponibles** | `mPepOrigen` | Presupuesto y FinOps (PEP) |
| **Presupuesto - Proyecto** | `getBoPep` | Presupuesto y FinOps (PEP) |
| **Presupuesto - Proyecto** | `getBoPep` | Presupuesto y FinOps (PEP) |
| **Subproyecto, Pep, Grafo** | `mspg` | Presupuesto y FinOps (PEP) |
| **Bandeja Quiebres Capex** | `getBandejaPresuOCCapex` | Quiebres Presupuestales |
| **Bandeja Quiebres Opex** | `getBandejaQuiebreOpex` | Quiebres Presupuestales |
| **Bandeja Quiebres Opex** | `getBandejaQuiebreOpex` | Quiebres Presupuestales |
| **Bandeja Solicitud VR** | `getBandejaSolicitudVr` | Vales de Reserva (VR) |
| **Bandeja Solicitud VR** | `getBandejaSolicitudVr` | Vales de Reserva (VR) |
| **Solicitud Gestión VR** | `getSolicitudVR` | Vales de Reserva (VR) |
| **Solicitud Gestión VR** | `getSolicitudVR` | Vales de Reserva (VR) |
| **Bandeja Orden Compra Reembolso** | `getBandejaOCReembolso` | Órdenes de Compra (OC) |
| **Bandeja de Habilitacion Presupuestal** | `banSolHabPre` | Órdenes de Compra (OC) |
| **Gestion Masiva de Orden Compra CAPEX** | `upMasiCreOcMen` | Órdenes de Compra (OC) |
| **Gestion Masiva de Orden Compra CAPEX** | `upMasiCreOcMen` | Órdenes de Compra (OC) |
| **Gestion de OC Opex - Clientes Externos** | `regCASolOpex` | Órdenes de Compra (OC) |

#### 🔹 `132` - `TERRITORIO_INGENIERIA_JEFE` (49 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Bandeja Validacion Diseño** | `preAprobdi` | Aprobaciones y Validaciones |
| **Bandeja Validacion de Obras** | `baVaPoPqt` | Aprobaciones y Validaciones |
| **Bandeja Cotización Sisegos** | `getBandejaCotizacionIndividual` | Cotizaciones y SISEGO |
| **Bandeja Validación Cotización Sisegos** | `getBandejaValidCotizacion` | Cotizaciones y SISEGO |
| **Consulta Cotizacion RED** | `bandejaCotizacionRed` | Cotizaciones y SISEGO |
| **Consultar Cotización Sisegos** | `getConsultaCotizacionInd` | Cotizaciones y SISEGO |
| **Registro Masivo Cot. CV** | `CV/Cotizaciones/masivo` | Cotizaciones y SISEGO |
| **Registro de Cotizacion RED** | `reCoti` | Cotizaciones y SISEGO |
| **Reporte Robot Cotización** | `getReporteRobot` | Cotizaciones y SISEGO |
| **Validar Cotizacion RED** | `valCoti` | Cotizaciones y SISEGO |
| **Validar Cotización Mayorista** | `getValidarCotizacionPex` | Cotizaciones y SISEGO |
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas |
| **Extractor** | `extrac` | Gestión de Obras e Itemplan |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |
| **Registro Itemplan** | `pqt_regindpo` | Gestión de Obras e Itemplan |
| **Registro Itemplan (Sin Rest. Zona)** | `pqt_regindpo?zona=true` | Gestión de Obras e Itemplan |
| **Registro Itemplan Masivo CV** | `getRegCvMasivo` | Gestión de Obras e Itemplan |
| **Reversión Trunco En Obra** | `pqt_reversionTrunco` | Gestión de Obras e Itemplan |
| **Reversión Licencia** | `pqt_reversionLic` | Licencias y Reembolsos |
| **Bandeja de Exceso Itemfault** | `mControlExceso` | Mantenimiento y Configuración |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |
| **Carga Cto - Robot** | `getCargaArchivoRobot` | Mantenimiento y Configuración |
| **Cuentas OPEX** | `mConfigOpexItem` | Mantenimiento y Configuración |
| **Mantenimiento kit** | `getKitPlantaExterna` | Mantenimiento y Configuración |
| **Proyecto Estación Partida** | `mantProyEstPart` | Mantenimiento y Configuración |
| **SubProyecto** | `getMantSubProyecto` | Mantenimiento y Configuración |
| **Bandeja Quiebres Itemplan Madre** | `getQuiebresMadre` | Obras Públicas e Itemplan Madre |
| **Bandeja Validacion de IP madre** | `banIMadreVali` | Obras Públicas e Itemplan Madre |
| **Bandeja de registro IP Madre** | `banIMadre` | Obras Públicas e Itemplan Madre |
| **Registro Itemplan OP** | `getRegItemOp` | Obras Públicas e Itemplan Madre |
| **Bandeja Aprobación - PIN** | `aprobInterna` | Planta Interna (PIN) |
| **Bandeja Cotización PIN** | `bandejaCotizacion` | Planta Interna (PIN) |
| **Cotización PIN - SISEGO** | `getCotizacionPinSisego` | Planta Interna (PIN) |
| **Registro Obra PIN** | `regindPI` | Planta Interna (PIN) |
| **Registro Obra PIN (Sin Rest. Zona)** | `regindPI?zona=true` | Planta Interna (PIN) |
| **Subproyecto Estación Partida PIN** | `mantPartSubProy` | Planta Interna (PIN) |
| **Listar PEPS** | `listar_pep` | Presupuesto y FinOps (PEP) |
| **PEP disponibles** | `mPepOrigen` | Presupuesto y FinOps (PEP) |
| **Presupuesto - Proyecto** | `getBoPep` | Presupuesto y FinOps (PEP) |
| **Subproyecto, Pep, Grafo** | `mspg` | Presupuesto y FinOps (PEP) |
| **Bandeja Quiebres Capex** | `getBandejaPresuOCCapex` | Quiebres Presupuestales |
| **Bandeja Quiebres Opex** | `getBandejaQuiebreOpex` | Quiebres Presupuestales |
| **Bandeja Solicitud VR** | `getBandejaSolicitudVr` | Vales de Reserva (VR) |
| **Solicitud Gestión VR** | `getSolicitudVR` | Vales de Reserva (VR) |
| **Bandeja de Habilitacion Presupuestal** | `banSolHabPre` | Órdenes de Compra (OC) |
| **Gestion Masiva de Orden Compra CAPEX** | `upMasiCreOcMen` | Órdenes de Compra (OC) |
| **Gestion de OC Opex - Clientes Externos** | `regCASolOpex` | Órdenes de Compra (OC) |

#### 🔹 `127` - `TERRITORIO_INGENIERIA_CONTRATAS` (44 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Form. En Aprobacion** | `obtFormularioEnAprobacion` | Aprobaciones y Validaciones |
| **Form. En Validacion** | `obtFormularioEnValidacion` | Aprobaciones y Validaciones |
| **Form. Pre Liquidado** | `obtFormularioPreLiquidado` | Aprobaciones y Validaciones |
| **Bandeja Pre - Certificación II** | `preAproMo2` | Certificación y Liquidación |
| **Form. Certificado** | `obtFormularioCertificado` | Certificación y Liquidación |
| **Seguimiento De Certificacion** | `repCertSla` | Certificación y Liquidación |
| **Bandeja Cotización Sisegos** | `getBandejaCotizacionIndividual` | Cotizaciones y SISEGO |
| **Consultar Cotización Sisegos** | `getConsultaCotizacionInd` | Cotizaciones y SISEGO |
| **Registro de Cotizacion RED** | `reCoti` | Cotizaciones y SISEGO |
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas |
| **Consulta** | `consulta` | Gestión de Obras e Itemplan |
| **Consulta Obras Deuda B2B** | `banPrepMo` | Gestión de Obras e Itemplan |
| **Consulta Obras Nuevas** | `consBanje` | Gestión de Obras e Itemplan |
| **Consulta de Evidencias** | `mConsultaZip` | Gestión de Obras e Itemplan |
| **Detalle de Obra** | `detalleObra` | Gestión de Obras e Itemplan |
| **Extractor** | `extrac` | Gestión de Obras e Itemplan |
| **Form. En Obra** | `obtFormularioEnObra` | Gestión de Obras e Itemplan |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |
| **Obras Nuevas** | `banConPre` | Gestión de Obras e Itemplan |
| **Bandeja SIOM** | `getBandejaSiom` | Integración SIOM |
| **Form. En Licencia** | `obtFormularioEnLicencia` | Licencias y Reembolsos |
| **Agenda CV** | `agendaEdi` | Mantenimiento y Configuración |
| **Bandeja Atencion Solicitud** | `getBandejaAtencionSolicitud` | Mantenimiento y Configuración |
| **Bandeja CV Diseño** | `getBandejaDisenoCv` | Mantenimiento y Configuración |
| **Bandeja Gestión CV** | `banEditCV` | Mantenimiento y Configuración |
| **Bandeja PO Rechazadas** | `bandejaRechazados` | Mantenimiento y Configuración |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |
| **Evaluacion de Contratas** | `repoCoti` | Mantenimiento y Configuración |
| **Form. Diseño** | `obtFormularioDiseno` | Mantenimiento y Configuración |
| **Form. Terminado** | `obtFormularioTerminado` | Mantenimiento y Configuración |
| **Liquidar PO MO** | `#!` | Mantenimiento y Configuración |
| **Reporte MAT - EECC** | `repMatSapPoEEECC` | Materiales y Logística SAP |
| **Reporte MAT - TDP** | `repMatSapPO` | Materiales y Logística SAP |
| **Bandeja Observacion de IP madre** | `banIMadreObs` | Obras Públicas e Itemplan Madre |
| **Consulta Itemplan Madre** | `banIMadreCon` | Obras Públicas e Itemplan Madre |
| **Bandeja Cotización PIN** | `bandejaCotizacion` | Planta Interna (PIN) |
| **Bandeja Pendiente PIN** | `bandPendientes` | Planta Interna (PIN) |
| **Librería Detalle PIN** | `detallePI` | Planta Interna (PIN) |
| **Librería Editar PIN** | `editPtrPI` | Planta Interna (PIN) |
| **Librería Registro PTR** | `plantaInterna` | Planta Interna (PIN) |
| **Listar PEPS** | `listar_pep` | Presupuesto y FinOps (PEP) |
| **Solicitud Gestión VR** | `getSolicitudVR` | Vales de Reserva (VR) |

#### 🔹 `143` - `TERRITORIO_INGENIERIA_CONTRATAS_JEFE` (4 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |

#### 🔹 `124` - `TERRITORIO_PEX_GESTOR` (17 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Bandeja Aprob** | `liqui` | Aprobaciones y Validaciones |
| **Bandeja Aprob (OPEX)** | `liquiOpex` | Aprobaciones y Validaciones |
| **Bandeja Validacion de Obras** | `baVaPoPqt` | Aprobaciones y Validaciones |
| **Registro de Cotizacion RED** | `reCoti` | Cotizaciones y SISEGO |
| **Validar Cotizacion RED** | `valCoti` | Cotizaciones y SISEGO |
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Extractor** | `extrac` | Gestión de Obras e Itemplan |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |
| **Registro Itemplan** | `pqt_regindpo` | Gestión de Obras e Itemplan |
| **Registro Itemplan O&M** | `getRegistrarItemOim` | Gestión de Obras e Itemplan |
| **Registro Itemplan O&M (Sin Rest. Zona)** | `getRegistrarItemOim?zona=true` | Gestión de Obras e Itemplan |
| **Bandeja Cancelación PO** | `cancelPO` | Mantenimiento y Configuración |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |
| **Listar PEPS** | `listar_pep` | Presupuesto y FinOps (PEP) |
| **Presupuesto - Proyecto** | `getBoPep` | Presupuesto y FinOps (PEP) |
| **Bandeja Solicitud VR** | `getBandejaSolicitudVr` | Vales de Reserva (VR) |
| **Solicitud Gestión VR** | `getSolicitudVR` | Vales de Reserva (VR) |

#### 🔹 `148` - `TERRITORIO_PEX_SUPERVISOR` (5 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas |
| **Extractor** | `extrac` | Gestión de Obras e Itemplan |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |
| **Analisis Economico** | `#!` | Mantenimiento y Configuración |

#### 🔹 `150` - `TERRITORIO_PEX_CERTIFICADOR` (14 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Bandeja Aprob** | `liqui` | Aprobaciones y Validaciones |
| **Bandeja Aprob (OPEX)** | `liquiOpex` | Aprobaciones y Validaciones |
| **Bandeja Validacion de Obras** | `baVaPoPqt` | Aprobaciones y Validaciones |
| **Registro de Cotizacion RED** | `reCoti` | Cotizaciones y SISEGO |
| **Validar Cotizacion RED** | `valCoti` | Cotizaciones y SISEGO |
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Extractor** | `extrac` | Gestión de Obras e Itemplan |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |
| **Bandeja Cancelación PO** | `cancelPO` | Mantenimiento y Configuración |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |
| **Listar PEPS** | `listar_pep` | Presupuesto y FinOps (PEP) |
| **Presupuesto - Proyecto** | `getBoPep` | Presupuesto y FinOps (PEP) |
| **Bandeja Solicitud VR** | `getBandejaSolicitudVr` | Vales de Reserva (VR) |
| **Solicitud Gestión VR** | `getSolicitudVR` | Vales de Reserva (VR) |

#### 🔹 `151` - `TERRITORIO_PEX_HFC_OPERACIONES` (38 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Bandeja Aprob** | `liqui` | Aprobaciones y Validaciones |
| **Bandeja Aprob (OPEX)** | `liquiOpex` | Aprobaciones y Validaciones |
| **Bandeja Validacion Diseño** | `preAprobdi` | Aprobaciones y Validaciones |
| **Bandeja Validacion de Obras** | `baVaPoPqt` | Aprobaciones y Validaciones |
| **Bandeja Validación Cotización Sisegos** | `getBandejaValidCotizacion` | Cotizaciones y SISEGO |
| **Consulta Cotizacion RED** | `bandejaCotizacionRed` | Cotizaciones y SISEGO |
| **Consultar Cotización Sisegos** | `getConsultaCotizacionInd` | Cotizaciones y SISEGO |
| **Registro de Cotizacion RED** | `reCoti` | Cotizaciones y SISEGO |
| **Validar Cotizacion RED** | `valCoti` | Cotizaciones y SISEGO |
| **Validar Cotización Mayorista** | `getValidarCotizacionPex` | Cotizaciones y SISEGO |
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Consulta Obras Nuevas** | `consBanje` | Gestión de Obras e Itemplan |
| **Consulta de Evidencias** | `mConsultaZip` | Gestión de Obras e Itemplan |
| **Extractor** | `extrac` | Gestión de Obras e Itemplan |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |
| **Obras Nuevas** | `banConPre` | Gestión de Obras e Itemplan |
| **Registro Itemplan** | `pqt_regindpo` | Gestión de Obras e Itemplan |
| **Registro Itemplan O&M** | `getRegistrarItemOim` | Gestión de Obras e Itemplan |
| **Registro Itemplan O&M (Sin Rest. Zona)** | `getRegistrarItemOim?zona=true` | Gestión de Obras e Itemplan |
| **Analisis Economico** | `#!` | Mantenimiento y Configuración |
| **Bandeja Cancelación PO** | `cancelPO` | Mantenimiento y Configuración |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |
| **Mantenimiento kit** | `getKitPlantaExterna` | Mantenimiento y Configuración |
| **Proyecto Estación Partida** | `mantProyEstPart` | Mantenimiento y Configuración |
| **Bandeja Observacion de IP madre** | `banIMadreObs` | Obras Públicas e Itemplan Madre |
| **Bandeja Validacion de IP madre** | `banIMadreVali` | Obras Públicas e Itemplan Madre |
| **Bandeja de registro IP Madre** | `banIMadre` | Obras Públicas e Itemplan Madre |
| **Consulta Itemplan Madre** | `banIMadreCon` | Obras Públicas e Itemplan Madre |
| **Registro Itemplan OP** | `getRegItemOp` | Obras Públicas e Itemplan Madre |
| **Registro Itemplan OP (Sin Rest. Zona)** | `getRegItemOp?zona=true` | Obras Públicas e Itemplan Madre |
| **Listar PEPS** | `listar_pep` | Presupuesto y FinOps (PEP) |
| **Presupuesto - Proyecto** | `getBoPep` | Presupuesto y FinOps (PEP) |
| **Subproyecto, Pep, Grafo** | `mspg` | Presupuesto y FinOps (PEP) |
| **Bandeja Quiebres Capex** | `getBandejaPresuOCCapex` | Quiebres Presupuestales |
| **Bandeja Quiebres Opex** | `getBandejaQuiebreOpex` | Quiebres Presupuestales |
| **Bandeja Solicitud VR** | `getBandejaSolicitudVr` | Vales de Reserva (VR) |
| **Solicitud Gestión VR** | `getSolicitudVR` | Vales de Reserva (VR) |
| **Bandeja de Habilitacion Presupuestal** | `banSolHabPre` | Órdenes de Compra (OC) |

#### 🔹 `125` - `TERRITORIO_PEX_JEFE` (4 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |

#### 🔹 `128` - `TERRITORIO_GERENTE` (4 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |

### 3. Familia Operación y Mantenimiento (O&M)

#### 🔹 `114` - `OYM_CENTROLIMA_GESTOR` (10 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Bandeja Validacion de Obras** | `baVaPoPqt` | Aprobaciones y Validaciones |
| **Consulta Cotizacion RED** | `bandejaCotizacionRed` | Cotizaciones y SISEGO |
| **Validar Cotizacion RED** | `valCoti` | Cotizaciones y SISEGO |
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |
| **Registro Itemplan** | `pqt_regindpo` | Gestión de Obras e Itemplan |
| **Registro Itemplan O&M** | `getRegistrarItemOim` | Gestión de Obras e Itemplan |
| **Registro Itemplan O&M (Sin Rest. Zona)** | `getRegistrarItemOim?zona=true` | Gestión de Obras e Itemplan |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |
| **Bandeja Quiebres Capex** | `getBandejaPresuOCCapex` | Quiebres Presupuestales |

#### 🔹 `115` - `OYM_NORORIENTE_GESTOR` (14 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Bandeja Validacion de Obras** | `baVaPoPqt` | Aprobaciones y Validaciones |
| **Registro de Cotizacion RED** | `reCoti` | Cotizaciones y SISEGO |
| **Validar Cotizacion RED** | `valCoti` | Cotizaciones y SISEGO |
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Extractor** | `extrac` | Gestión de Obras e Itemplan |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |
| **Registro Itemplan O&M** | `getRegistrarItemOim` | Gestión de Obras e Itemplan |
| **Registro Itemplan O&M (Sin Rest. Zona)** | `getRegistrarItemOim?zona=true` | Gestión de Obras e Itemplan |
| **Registro Obra PIN** | `regindPI` | Planta Interna (PIN) |
| **Registro Obra PIN (Sin Rest. Zona)** | `regindPI?zona=true` | Planta Interna (PIN) |
| **Listar PEPS** | `listar_pep` | Presupuesto y FinOps (PEP) |
| **Presupuesto - Proyecto** | `getBoPep` | Presupuesto y FinOps (PEP) |
| **Bandeja Quiebres Capex** | `getBandejaPresuOCCapex` | Quiebres Presupuestales |
| **Bandeja Solicitud VR** | `getBandejaSolicitudVr` | Vales de Reserva (VR) |

#### 🔹 `152` - `OYM_SUPERVISOR` (4 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas |
| **Extractor** | `extrac` | Gestión de Obras e Itemplan |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |

#### 🔹 `121` - `OYM_JEFE` (15 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Bandeja Validacion de Obras** | `baVaPoPqt` | Aprobaciones y Validaciones |
| **Registro de Cotizacion RED** | `reCoti` | Cotizaciones y SISEGO |
| **Validar Cotizacion RED** | `valCoti` | Cotizaciones y SISEGO |
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |
| **Proyecto - Sub Proyecto** | `mproyecto` | Mantenimiento y Configuración |
| **Proyecto - Sub Proyecto P** | `pqt_mproyecto` | Mantenimiento y Configuración |
| **SubProyecto** | `getMantSubProyecto` | Mantenimiento y Configuración |
| **Presupuesto - Proyecto** | `getBoPep` | Presupuesto y FinOps (PEP) |
| **Subproyecto, Pep, Grafo** | `mspg` | Presupuesto y FinOps (PEP) |
| **Bandeja Quiebres Capex** | `getBandejaPresuOCCapex` | Quiebres Presupuestales |
| **Consulta Log SubProyecto** | `getLogSubProyecto` | Seguridad, Usuarios y Auditoría |

#### 🔹 `122` - `OYM_GERENTE` (4 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |

### 4. Familia Aseguramiento de Calidad

#### 🔹 `154` - `CALIDAD_BUCLE_GESTOR` (14 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |
| **Cambiar EECC & Sub Proyecto** | `changeecmas` | Mantenimiento y Configuración |
| **Proyecto - Sub Proyecto P** | `pqt_mproyecto` | Mantenimiento y Configuración |
| **SubProyecto** | `getMantSubProyecto` | Mantenimiento y Configuración |
| **Bandeja Aprobación - PIN** | `aprobInterna` | Planta Interna (PIN) |
| **Bandeja Validación PIN** | `bandejaValidacion` | Planta Interna (PIN) |
| **Registro Obra PIN** | `regindPI` | Planta Interna (PIN) |
| **Listar PEPS** | `listar_pep` | Presupuesto y FinOps (PEP) |
| **PEP disponibles** | `mPepOrigen` | Presupuesto y FinOps (PEP) |
| **Presupuesto - Proyecto** | `getBoPep` | Presupuesto y FinOps (PEP) |
| **Subproyecto, Pep, Grafo** | `mspg` | Presupuesto y FinOps (PEP) |

#### 🔹 `156` - `CALIDAD_BUCLE_GESTOR_APROBADOR` (12 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |
| **Cambiar EECC & Sub Proyecto** | `changeecmas` | Mantenimiento y Configuración |
| **Proyecto - Sub Proyecto P** | `pqt_mproyecto` | Mantenimiento y Configuración |
| **Bandeja Aprobación - PIN** | `aprobInterna` | Planta Interna (PIN) |
| **Bandeja Validación PIN** | `bandejaValidacion` | Planta Interna (PIN) |
| **Registro Obra PIN** | `regindPI` | Planta Interna (PIN) |
| **Listar PEPS** | `listar_pep` | Presupuesto y FinOps (PEP) |
| **PEP disponibles** | `mPepOrigen` | Presupuesto y FinOps (PEP) |
| **Presupuesto - Proyecto** | `getBoPep` | Presupuesto y FinOps (PEP) |
| **Subproyecto, Pep, Grafo** | `mspg` | Presupuesto y FinOps (PEP) |

#### 🔹 `155` - `CALIDAD_SBEFLM_GESTOR` (13 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |
| **Cambiar EECC & Sub Proyecto** | `changeecmas` | Mantenimiento y Configuración |
| **Proyecto - Sub Proyecto P** | `pqt_mproyecto` | Mantenimiento y Configuración |
| **Bandeja Aprobación - PIN** | `aprobInterna` | Planta Interna (PIN) |
| **Bandeja Validación PIN** | `bandejaValidacion` | Planta Interna (PIN) |
| **Registro Obra PIN** | `regindPI` | Planta Interna (PIN) |
| **Listar PEPS** | `listar_pep` | Presupuesto y FinOps (PEP) |
| **PEP disponibles** | `mPepOrigen` | Presupuesto y FinOps (PEP) |
| **Presupuesto - Proyecto** | `getBoPep` | Presupuesto y FinOps (PEP) |
| **Subproyecto, Pep, Grafo** | `mspg` | Presupuesto y FinOps (PEP) |

#### 🔹 `157` - `CALIDAD_SBEFLM_GESTOR_APROBADOR` (13 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |
| **Cambiar EECC & Sub Proyecto** | `changeecmas` | Mantenimiento y Configuración |
| **Proyecto - Sub Proyecto P** | `pqt_mproyecto` | Mantenimiento y Configuración |
| **Bandeja Aprobación - PIN** | `aprobInterna` | Planta Interna (PIN) |
| **Bandeja Validación PIN** | `bandejaValidacion` | Planta Interna (PIN) |
| **Registro Obra PIN** | `regindPI` | Planta Interna (PIN) |
| **Listar PEPS** | `listar_pep` | Presupuesto y FinOps (PEP) |
| **PEP disponibles** | `mPepOrigen` | Presupuesto y FinOps (PEP) |
| **Presupuesto - Proyecto** | `getBoPep` | Presupuesto y FinOps (PEP) |
| **Subproyecto, Pep, Grafo** | `mspg` | Presupuesto y FinOps (PEP) |

#### 🔹 `158` - `CALIDAD_JEFE` (13 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |
| **Cambiar EECC & Sub Proyecto** | `changeecmas` | Mantenimiento y Configuración |
| **Proyecto - Sub Proyecto P** | `pqt_mproyecto` | Mantenimiento y Configuración |
| **Bandeja Aprobación - PIN** | `aprobInterna` | Planta Interna (PIN) |
| **Bandeja Validación PIN** | `bandejaValidacion` | Planta Interna (PIN) |
| **Registro Obra PIN** | `regindPI` | Planta Interna (PIN) |
| **Listar PEPS** | `listar_pep` | Presupuesto y FinOps (PEP) |
| **PEP disponibles** | `mPepOrigen` | Presupuesto y FinOps (PEP) |
| **Presupuesto - Proyecto** | `getBoPep` | Presupuesto y FinOps (PEP) |
| **Subproyecto, Pep, Grafo** | `mspg` | Presupuesto y FinOps (PEP) |

#### 🔹 `159` - `CALIDAD_GERENTE` (4 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |

### 5. Familia Planificación y Accesos

#### 🔹 `112` - `PLANESTRATEGICA_CONTROLADOR` (15 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Dashboard Control de Obras** | `getDashBoardSituacion` | Dashboards y Monitoreo |
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Extractor** | `extrac` | Gestión de Obras e Itemplan |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |
| **Bandeja Orden Compra IP Madre** | `ocItemplanMadre` | Obras Públicas e Itemplan Madre |
| **Bandeja Quiebres Itemplan Madre** | `getQuiebresMadre` | Obras Públicas e Itemplan Madre |
| **Bandeja Quiebres Capex** | `getBandejaPresuOCCapex` | Quiebres Presupuestales |
| **Bandeja Quiebres Opex** | `getBandejaQuiebreOpex` | Quiebres Presupuestales |
| **Atencion Masiva de Orden Compra CAPEX - OPEX** | `upMasiOcMen` | Órdenes de Compra (OC) |
| **Bandeja Orden Compra CAPEX** | `createOC` | Órdenes de Compra (OC) |
| **Bandeja Orden Compra OPEX** | `mCreacionOCItemplan` | Órdenes de Compra (OC) |
| **Bandeja de Habilitacion Presupuestal** | `banSolHabPre` | Órdenes de Compra (OC) |
| **Gestion Masiva de Orden Compra CAPEX** | `upMasiCreOcMen` | Órdenes de Compra (OC) |
| **Gestion de OC Opex - Clientes Externos** | `regCASolOpex` | Órdenes de Compra (OC) |

#### 🔹 `116` - `PLANACCESOS_MOVIL_GESTOR` (4 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Extractor** | `extrac` | Gestión de Obras e Itemplan |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |

#### 🔹 `135` - `PLANACCESOS_FIJO_GESTOR` (1 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |

#### 🔹 `134` - `PLANACCESOS_HOMOLOGACION_GESTOR` (1 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |

#### 🔹 `146` - `PLANACCESOS_TRANSPORTE_GESTOR` (22 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Liquidación Administrativa** | `liquidise` | Aprobaciones y Validaciones |
| **Diagnostico Pep Sisegos** | `banPepSise` | Cotizaciones y SISEGO |
| **Registro de Cotizacion RED** | `reCoti` | Cotizaciones y SISEGO |
| **Validar Cotizacion RED** | `valCoti` | Cotizaciones y SISEGO |
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Extractor** | `extrac` | Gestión de Obras e Itemplan |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |
| **Registro Itemplan** | `pqt_regindpo` | Gestión de Obras e Itemplan |
| **Registro Itemplan (Sin Rest. Zona)** | `pqt_regindpo?zona=true` | Gestión de Obras e Itemplan |
| **Registro Itemplan O&M** | `getRegistrarItemOim` | Gestión de Obras e Itemplan |
| **Registro Itemplan O&M (Sin Rest. Zona)** | `getRegistrarItemOim?zona=true` | Gestión de Obras e Itemplan |
| **Reversión Licencia** | `pqt_reversionLic` | Licencias y Reembolsos |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |
| **Cambio PO Diseño** | `getBandejaCambioPo` | Mantenimiento y Configuración |
| **Cuentas OPEX** | `mConfigOpexItem` | Mantenimiento y Configuración |
| **Estatus CAPEX** | `reporte_toro` | Mantenimiento y Configuración |
| **Pre-Diseño** | `getPruebaGoogleMaps` | Mantenimiento y Configuración |
| **ItemplanMadre - PEP2** | `getBandejaItemMadrePep` | Obras Públicas e Itemplan Madre |
| **Estatus Presupuesto** | `estatusP` | Presupuesto y FinOps (PEP) |
| **Listar PEPS** | `listar_pep` | Presupuesto y FinOps (PEP) |
| **PEP disponibles** | `mPepOrigen` | Presupuesto y FinOps (PEP) |
| **Subproyecto, Pep, Grafo** | `mspg` | Presupuesto y FinOps (PEP) |

#### 🔹 `142` - `PLANACCESOS_JEFE` (4 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |

#### 🔹 `123` - `PLANACCESOS_GERENTE` (4 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |

### 6. Familia Negocio Mayorista y SISEGO

#### 🔹 `111` - `IMPLANTACION_SISEGOS_GESTOR` (10 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Bandeja Validacion de Obras** | `baVaPoPqt` | Aprobaciones y Validaciones |
| **Bandeja Cotización Sisegos** | `getBandejaCotizacionIndividual` | Cotizaciones y SISEGO |
| **Consultar Cotización Sisegos** | `getConsultaCotizacionInd` | Cotizaciones y SISEGO |
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Extractor** | `extrac` | Gestión de Obras e Itemplan |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |
| **Listar PEPS** | `listar_pep` | Presupuesto y FinOps (PEP) |
| **Bandeja Quiebres Capex** | `getBandejaPresuOCCapex` | Quiebres Presupuestales |
| **Bandeja Quiebres Opex** | `getBandejaQuiebreOpex` | Quiebres Presupuestales |

#### 🔹 `113` - `MAYORISTA_GESTOR` (14 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Registro de Cotizacion RED** | `reCoti` | Cotizaciones y SISEGO |
| **Validar Cotización Mayorista** | `getValidarCotizacionPex` | Cotizaciones y SISEGO |
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Consulta de Evidencias** | `mConsultaZip` | Gestión de Obras e Itemplan |
| **Extractor** | `extrac` | Gestión de Obras e Itemplan |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |
| **Registro Itemplan** | `pqt_regindpo` | Gestión de Obras e Itemplan |
| **Registro Itemplan (Sin Rest. Zona)** | `pqt_regindpo?zona=true` | Gestión de Obras e Itemplan |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |
| **Bandeja Aprobación - PIN** | `aprobInterna` | Planta Interna (PIN) |
| **Registro Obra PIN** | `regindPI` | Planta Interna (PIN) |
| **Registro Obra PIN (Sin Rest. Zona)** | `regindPI?zona=true` | Planta Interna (PIN) |
| **Bandeja Quiebres Capex** | `getBandejaPresuOCCapex` | Quiebres Presupuestales |
| **Bandeja Quiebres Opex** | `getBandejaQuiebreOpex` | Quiebres Presupuestales |

#### 🔹 `137` - `MAYORISTA_JEFE` (4 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |

#### 🔹 `138` - `MAYORISTA_GERENTE` (3 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Firma Digital Capex** | `getBandejaPdtActa` | Firmas Digitales y Actas |
| **Firma Digital Opex** | `getBandejaPdtActaOpex` | Firmas Digitales y Actas |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |

### 7. Familia Soporte Operativo, RPA y SoD

#### 🔹 `103` - `PLANESTRATEGICA_RPA` (9 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Extractor** | `extrac` | Gestión de Obras e Itemplan |
| **Extractor** | `extrac` | Gestión de Obras e Itemplan |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |
| **Bandeja Orden Compra IP Madre** | `ocItemplanMadre` | Obras Públicas e Itemplan Madre |
| **Atencion Masiva de Orden Compra CAPEX - OPEX** | `upMasiOcMen` | Órdenes de Compra (OC) |
| **Atencion Masiva de Orden Compra CAPEX - OPEX** | `upMasiOcMen` | Órdenes de Compra (OC) |
| **Bandeja Orden Compra CAPEX** | `createOC` | Órdenes de Compra (OC) |
| **Bandeja Orden Compra OPEX** | `mCreacionOCItemplan` | Órdenes de Compra (OC) |

#### 🔹 `106` - `DESPLIEGUE_SOPORTE` (87 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Bandeja Aprob** | `liqui` | Aprobaciones y Validaciones |
| **Bandeja Aprob (OPEX)** | `liquiOpex` | Aprobaciones y Validaciones |
| **Bandeja Pre Aprob** | `preAprob` | Aprobaciones y Validaciones |
| **Bandeja Validacion Diseño** | `preAprobdi` | Aprobaciones y Validaciones |
| **Bandeja Validacion de Obras** | `baVaPoPqt` | Aprobaciones y Validaciones |
| **Reporte Validación Promotor** | `repValidacionPromotor` | Aprobaciones y Validaciones |
| **Bandeja Espera Cotizacion** | `getBandejaEspera` | Cotizaciones y SISEGO |
| **Bandeja Validación Cotización Sisegos** | `getBandejaValidCotizacion` | Cotizaciones y SISEGO |
| **Consulta Cotizacion RED** | `bandejaCotizacionRed` | Cotizaciones y SISEGO |
| **Consultar Cotización Sisegos** | `getConsultaCotizacionInd` | Cotizaciones y SISEGO |
| **Diagnostico Pep Sisegos** | `banPepSise` | Cotizaciones y SISEGO |
| **Evaluacion PEP SISEGO** | `sisegoEvaluar` | Cotizaciones y SISEGO |
| **Registro de Cotizacion RED** | `reCoti` | Cotizaciones y SISEGO |
| **Reporte Robot Cotización** | `getReporteRobot` | Cotizaciones y SISEGO |
| **Validar Cotizacion RED** | `valCoti` | Cotizaciones y SISEGO |
| **Validar Cotización Mayorista** | `getValidarCotizacionPex` | Cotizaciones y SISEGO |
| **Dashboard Control de Obras** | `getDashBoardSituacion` | Dashboards y Monitoreo |
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **Consulta de Evidencias** | `mConsultaZip` | Gestión de Obras e Itemplan |
| **Extractor** | `extrac` | Gestión de Obras e Itemplan |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |
| **Registro Itemplan** | `pqt_regindpo` | Gestión de Obras e Itemplan |
| **Registro Itemplan (Sin Rest. Zona)** | `pqt_regindpo?zona=true` | Gestión de Obras e Itemplan |
| **Registro Itemplan O&M** | `getRegistrarItemOim` | Gestión de Obras e Itemplan |
| **Registro Itemplan O&M (Sin Rest. Zona)** | `getRegistrarItemOim?zona=true` | Gestión de Obras e Itemplan |
| **Reversión Trunco En Obra** | `pqt_reversionTrunco` | Gestión de Obras e Itemplan |
| **Bandeja Atencion Solicitud** | `getBandejaAtencionSolicitud` | Mantenimiento y Configuración |
| **Bandeja Cancelación PO** | `cancelPO` | Mantenimiento y Configuración |
| **Bandeja PO Rechazadas** | `bandejaRechazados` | Mantenimiento y Configuración |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |
| **Cambio PO Diseño** | `getBandejaCambioPo` | Mantenimiento y Configuración |
| **Cuentas OPEX** | `mConfigOpexItem` | Mantenimiento y Configuración |
| **Estatus CAPEX** | `reporte_toro` | Mantenimiento y Configuración |
| **Mant. Linea OPEX** | `getLineaOpex` | Mantenimiento y Configuración |
| **Mantenimiento Jefatura** | `mantJefatura` | Mantenimiento y Configuración |
| **Mantenimiento de proveedores** | `Proveedores` | Mantenimiento y Configuración |
| **Mantenimiento kit** | `getKitPlantaExterna` | Mantenimiento y Configuración |
| **Partidas - PEX** | `mantPartidas` | Mantenimiento y Configuración |
| **Pre-Diseño** | `getPruebaGoogleMaps` | Mantenimiento y Configuración |
| **Proyecto - Sub Proyecto P** | `pqt_mproyecto` | Mantenimiento y Configuración |
| **Proyecto Estación Partida** | `mantProyEstPart` | Mantenimiento y Configuración |
| **Registro Masivo Integral** | `getRegCvIntegralMasivo` | Mantenimiento y Configuración |
| **Regularización Evidencia** | `regularizarEvidenciaItemplan` | Mantenimiento y Configuración |
| **Reporte Trunco Promotor** | `repTruncoPromotor` | Mantenimiento y Configuración |
| **SubProyecto** | `getMantSubProyecto` | Mantenimiento y Configuración |
| **Mantenimiento Almacen** | `mantAlmacen` | Materiales y Logística SAP |
| **Materiales** | `mantMaterial` | Materiales y Logística SAP |
| **Reporte MAT - EECC** | `repMatSapPoEEECC` | Materiales y Logística SAP |
| **Reporte MAT - TDP** | `repMatSapPO` | Materiales y Logística SAP |
| **Reporte MAT EECC Mensual** | `repxEECCMatSapPO` | Materiales y Logística SAP |
| **Transferencias SAP V2** | `sapfiv2` | Materiales y Logística SAP |
| **Bandeja Observacion de IP madre** | `banIMadreObs` | Obras Públicas e Itemplan Madre |
| **Bandeja Orden Compra IP Madre** | `ocItemplanMadre` | Obras Públicas e Itemplan Madre |
| **Bandeja Quiebres Itemplan Madre** | `getQuiebresMadre` | Obras Públicas e Itemplan Madre |
| **Bandeja Validacion de IP madre** | `banIMadreVali` | Obras Públicas e Itemplan Madre |
| **Bandeja de registro IP Madre** | `banIMadre` | Obras Públicas e Itemplan Madre |
| **Consulta Itemplan Madre** | `banIMadreCon` | Obras Públicas e Itemplan Madre |
| **Estatus Obras Publicas** | `repOPxSubproy` | Obras Públicas e Itemplan Madre |
| **ItemplanMadre - PEP2** | `getBandejaItemMadrePep` | Obras Públicas e Itemplan Madre |
| **Registro Itemplan OP** | `getRegItemOp` | Obras Públicas e Itemplan Madre |
| **Registro Itemplan OP (Sin Rest. Zona)** | `getRegItemOp?zona=true` | Obras Públicas e Itemplan Madre |
| **Bandeja Aprobación - PIN** | `aprobInterna` | Planta Interna (PIN) |
| **Bandeja Cotización PIN** | `bandejaCotizacion` | Planta Interna (PIN) |
| **Bandeja Pendiente PIN** | `bandPendientes` | Planta Interna (PIN) |
| **Bandeja Validación PIN** | `bandejaValidacion` | Planta Interna (PIN) |
| **Cotización PIN - SISEGO** | `getCotizacionPinSisego` | Planta Interna (PIN) |
| **Detalle Certificación PIN** | `banPiCer` | Planta Interna (PIN) |
| **Partidas - PIN** | `regActSubPI` | Planta Interna (PIN) |
| **Registro Obra PIN** | `regindPI` | Planta Interna (PIN) |
| **Registro Obra PIN (Sin Rest. Zona)** | `regindPI?zona=true` | Planta Interna (PIN) |
| **Reporte Certificación PIN** | `bandejaCertificacion` | Planta Interna (PIN) |
| **Reporte Detalle Certificación PIN** | `getReportePI` | Planta Interna (PIN) |
| **Subproyecto Estación Partida PIN** | `mantPartSubProy` | Planta Interna (PIN) |
| **Estatus Presupuesto** | `estatusP` | Presupuesto y FinOps (PEP) |
| **Listar PEPS** | `listar_pep` | Presupuesto y FinOps (PEP) |
| **Listar PEPS Moviles** | `mMovilesPep` | Presupuesto y FinOps (PEP) |
| **PEP disponibles** | `mPepOrigen` | Presupuesto y FinOps (PEP) |
| **Presupuesto - Proyecto** | `getBoPep` | Presupuesto y FinOps (PEP) |
| **Subproyecto, Pep, Grafo** | `mspg` | Presupuesto y FinOps (PEP) |
| **Bandeja Quiebres Capex** | `getBandejaPresuOCCapex` | Quiebres Presupuestales |
| **Bandeja Quiebres Opex** | `getBandejaQuiebreOpex` | Quiebres Presupuestales |
| **Control De Tramas** | `getControlTramas` | Seguridad, Usuarios y Auditoría |
| **Bandeja Solicitud VR** | `getBandejaSolicitudVr` | Vales de Reserva (VR) |
| **Solicitud Gestión VR** | `getSolicitudVR` | Vales de Reserva (VR) |
| **Bandeja Orden Compra CAPEX** | `createOC` | Órdenes de Compra (OC) |
| **Bandeja Orden Compra OPEX** | `mCreacionOCItemplan` | Órdenes de Compra (OC) |
| **Bandeja de Habilitacion Presupuestal** | `banSolHabPre` | Órdenes de Compra (OC) |

#### 🔹 `149` - `TI_SOPORTE` (122 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Bandeja Aprob** | `liqui` | Aprobaciones y Validaciones |
| **Bandeja Aprob (OPEX)** | `liquiOpex` | Aprobaciones y Validaciones |
| **Bandeja Pre Aprob** | `preAprob` | Aprobaciones y Validaciones |
| **Bandeja Validacion Diseño** | `preAprobdi` | Aprobaciones y Validaciones |
| **Bandeja Validacion de Obras** | `baVaPoPqt` | Aprobaciones y Validaciones |
| **Liquidación Administrativa** | `liquidise` | Aprobaciones y Validaciones |
| **Reporte Validación Promotor** | `repValidacionPromotor` | Aprobaciones y Validaciones |
| **Validación Masiva Reembolsos** | `Reembolso/AtencionMasivaOC` | Aprobaciones y Validaciones |
| **Validación Reembolsos** | `getBandejaReembolsoLicencia` | Aprobaciones y Validaciones |
| **Cambiar numero certificacion** | `mantenimiento_general/cambiar_numero_certificacion` | Certificación y Liquidación |
| **Seguimiento De Certificacion** | `repCertSla` | Certificación y Liquidación |
| **Bandeja Cotización Sisegos** | `getBandejaCotizacionIndividual` | Cotizaciones y SISEGO |
| **Bandeja Espera Cotizacion** | `getBandejaEspera` | Cotizaciones y SISEGO |
| **Bandeja Validación Cotización Sisegos** | `getBandejaValidCotizacion` | Cotizaciones y SISEGO |
| **Consulta Cotizacion RED** | `bandejaCotizacionRed` | Cotizaciones y SISEGO |
| **Consultar Cotización Sisegos** | `getConsultaCotizacionInd` | Cotizaciones y SISEGO |
| **Diagnostico Pep Sisegos** | `banPepSise` | Cotizaciones y SISEGO |
| **Registro Masivo Cot. CV** | `CV/Cotizaciones/masivo` | Cotizaciones y SISEGO |
| **Registro de Cotizacion RED** | `reCoti` | Cotizaciones y SISEGO |
| **Reporte Robot Cotización** | `getReporteRobot` | Cotizaciones y SISEGO |
| **Validar Cotizacion RED** | `valCoti` | Cotizaciones y SISEGO |
| **Validar Cotización Mayorista** | `getValidarCotizacionPex` | Cotizaciones y SISEGO |
| **Dashboard Control de Obras** | `getDashBoardSituacion` | Dashboards y Monitoreo |
| **Incident Board** | `support_channel` | Dashboards y Monitoreo |
| **SP Board** | `getTeamBoard` | Dashboards y Monitoreo |
| **Consulta Obras Nuevas** | `consBanje` | Gestión de Obras e Itemplan |
| **Consulta de Evidencias** | `mConsultaZip` | Gestión de Obras e Itemplan |
| **Extractor** | `extrac` | Gestión de Obras e Itemplan |
| **Generar Reporte estatus de Obra** | `repCertOL` | Gestión de Obras e Itemplan |
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |
| **Obras Deuda B2B** | `getControlPreMo` | Gestión de Obras e Itemplan |
| **Obras Nuevas** | `banConPre` | Gestión de Obras e Itemplan |
| **Registro Itemplan** | `pqt_regindpo` | Gestión de Obras e Itemplan |
| **Registro Itemplan (Sin Rest. Zona)** | `pqt_regindpo?zona=true` | Gestión de Obras e Itemplan |
| **Registro Itemplan Masivo CV** | `getRegCvMasivo` | Gestión de Obras e Itemplan |
| **Registro Itemplan O&M** | `getRegistrarItemOim` | Gestión de Obras e Itemplan |
| **Registro Itemplan O&M (Sin Rest. Zona)** | `getRegistrarItemOim?zona=true` | Gestión de Obras e Itemplan |
| **Entidad de Licencias** | `mantEntidad` | Licencias y Reembolsos |
| **Motivos de Reembolso** | `Reembolso/Motivos` | Licencias y Reembolsos |
| **Reversión Licencia** | `pqt_reversionLic` | Licencias y Reembolsos |
| **Actualizar Reportes OFF LINE** | `reloadAllReport` | Mantenimiento y Configuración |
| **Analisis Economico** | `#!` | Mantenimiento y Configuración |
| **Area & Estación** | `EstacionArea` | Mantenimiento y Configuración |
| **Bandeja Atencion Solicitud** | `getBandejaAtencionSolicitud` | Mantenimiento y Configuración |
| **Bandeja Cancelación PO** | `cancelPO` | Mantenimiento y Configuración |
| **Bandeja de Exceso Itemfault** | `mControlExceso` | Mantenimiento y Configuración |
| **Bienvenido** | `paquetizado` | Mantenimiento y Configuración |
| **Cambiar EECC & Sub Proyecto** | `changeecmas` | Mantenimiento y Configuración |
| **Central** | `pqt_mcentral` | Mantenimiento y Configuración |
| **Configuración Pre-diseño** | `getPreDisenoDigitalMantenimiento` | Mantenimiento y Configuración |
| **Contrato Marco** | `getMantContratoMarco` | Mantenimiento y Configuración |
| **Cuentas OPEX** | `mConfigOpexItem` | Mantenimiento y Configuración |
| **Evaluacion de Contratas** | `repoCoti` | Mantenimiento y Configuración |
| **Importacion De Templates** | `registrar_presupuestal` | Mantenimiento y Configuración |
| **Mant. Linea OPEX** | `getLineaOpex` | Mantenimiento y Configuración |
| **Mant. Linea Opex Proveedor** | `getMantLineaOpexProveedor` | Mantenimiento y Configuración |
| **Mantenimiento Jefatura** | `mantJefatura` | Mantenimiento y Configuración |
| **Mantenimiento Rango UIP de partidas** | `PartidaXRangoUip/main` | Mantenimiento y Configuración |
| **Mantenimiento Relacion por Partida Pqt** | `RelacionXPartidaPqt/main` | Mantenimiento y Configuración |
| **Mantenimiento Tipo Preciario** | `PqtPartidasPaquetizadasXEstacion/main` | Mantenimiento y Configuración |
| **Mantenimiento de Rangos UIP Paquetizado** | `RangoUip/main` | Mantenimiento y Configuración |
| **Mantenimiento kit** | `getKitPlantaExterna` | Mantenimiento y Configuración |
| **Partidas - PEX** | `mantPartidas` | Mantenimiento y Configuración |
| **Pre-Diseño** | `getPruebaGoogleMaps` | Mantenimiento y Configuración |
| **Proyecto - Sub Proyecto P** | `pqt_mproyecto` | Mantenimiento y Configuración |
| **Proyecto Estación Partida** | `mantProyEstPart` | Mantenimiento y Configuración |
| **Registro Masivo Integral** | `getRegCvIntegralMasivo` | Mantenimiento y Configuración |
| **Reporte Trunco Promotor** | `repTruncoPromotor` | Mantenimiento y Configuración |
| **SubProyecto** | `getMantSubProyecto` | Mantenimiento y Configuración |
| **Transferencia Sirope** | `upSirope` | Mantenimiento y Configuración |
| **Cargar Archivo SAP Materiales PO** | `cargarSapMatPO` | Materiales y Logística SAP |
| **Mantenimiento Almacen** | `mantAlmacen` | Materiales y Logística SAP |
| **Materiales** | `mantMaterial` | Materiales y Logística SAP |
| **Reporte MAT EECC Mensual** | `repxEECCMatSapPO` | Materiales y Logística SAP |
| **Transferencias SAP V2** | `sapfiv2` | Materiales y Logística SAP |
| **Bandeja Cotizacion** | `consultaItemfaultCoti` | Obras Públicas e Itemplan Madre |
| **Bandeja Observacion de IP madre** | `banIMadreObs` | Obras Públicas e Itemplan Madre |
| **Bandeja Orden Compra IP Madre** | `ocItemplanMadre` | Obras Públicas e Itemplan Madre |
| **Bandeja Quiebres Itemplan Madre** | `getQuiebresMadre` | Obras Públicas e Itemplan Madre |
| **Bandeja Validacion de IP madre** | `banIMadreVali` | Obras Públicas e Itemplan Madre |
| **Bandeja de registro IP Madre** | `banIMadre` | Obras Públicas e Itemplan Madre |
| **Consulta Itemplan Madre** | `banIMadreCon` | Obras Públicas e Itemplan Madre |
| **ItemplanMadre - PEP2** | `getBandejaItemMadrePep` | Obras Públicas e Itemplan Madre |
| **Registro Itemplan OP** | `getRegItemOp` | Obras Públicas e Itemplan Madre |
| **Registro Itemplan OP (Sin Rest. Zona)** | `getRegItemOp?zona=true` | Obras Públicas e Itemplan Madre |
| **Bandeja Aprobación - PIN** | `aprobInterna` | Planta Interna (PIN) |
| **Bandeja Cotización PIN** | `bandejaCotizacion` | Planta Interna (PIN) |
| **Bandeja Pendiente PIN** | `bandPendientes` | Planta Interna (PIN) |
| **Bandeja Validación PIN** | `bandejaValidacion` | Planta Interna (PIN) |
| **Cotización PIN - SISEGO** | `getCotizacionPinSisego` | Planta Interna (PIN) |
| **Partidas - PIN** | `regActSubPI` | Planta Interna (PIN) |
| **Registro Obra PIN** | `regindPI` | Planta Interna (PIN) |
| **Registro Obra PIN (Sin Rest. Zona)** | `regindPI?zona=true` | Planta Interna (PIN) |
| **Reporte Certificación PIN** | `bandejaCertificacion` | Planta Interna (PIN) |
| **Reporte Detalle Certificación PIN** | `getReportePI` | Planta Interna (PIN) |
| **Subproyecto Estación Partida PIN** | `mantPartSubProy` | Planta Interna (PIN) |
| **Ejecucion Presupuestal** | `dashboard_presupuestal` | Presupuesto y FinOps (PEP) |
| **Listar PEPS** | `listar_pep` | Presupuesto y FinOps (PEP) |
| **PEP disponibles** | `mPepOrigen` | Presupuesto y FinOps (PEP) |
| **Presupuesto - Proyecto** | `getBoPep` | Presupuesto y FinOps (PEP) |
| **Subproyecto, Pep, Grafo** | `mspg` | Presupuesto y FinOps (PEP) |
| **Bandeja Quiebres Capex** | `getBandejaPresuOCCapex` | Quiebres Presupuestales |
| **Bandeja Quiebres Opex** | `getBandejaQuiebreOpex` | Quiebres Presupuestales |
| **Motivos Quiebre - No Robot** | `Quiebres/CatalogNoBot` | Quiebres Presupuestales |
| **Motivos Quiebre - Robot** | `Quiebres/Catalog` | Quiebres Presupuestales |
| **Administracion de usuarios** | `getAdmUsuario` | Seguridad, Usuarios y Auditoría |
| **Control De Tramas** | `getControlTramas` | Seguridad, Usuarios y Auditoría |
| **Perfil - Acceso** | `mpermiperfil` | Seguridad, Usuarios y Auditoría |
| **Usuarios** | `mUsuario` | Seguridad, Usuarios y Auditoría |
| **Bandeja Solicitud VR** | `getBandejaSolicitudVr` | Vales de Reserva (VR) |
| **Dashboard Gestion VR** | `getDashboardValeReserva` | Vales de Reserva (VR) |
| **Solicitud Gestión VR** | `getSolicitudVR` | Vales de Reserva (VR) |
| **Atencion Masiva de Orden Compra CAPEX - OPEX** | `upMasiOcMen` | Órdenes de Compra (OC) |
| **Bandeja Orden Compra CAPEX** | `createOC` | Órdenes de Compra (OC) |
| **Bandeja Orden Compra OPEX** | `mCreacionOCItemplan` | Órdenes de Compra (OC) |
| **Bandeja Orden Compra Reembolso** | `getBandejaOCReembolso` | Órdenes de Compra (OC) |
| **Bandeja de Habilitacion Presupuestal** | `banSolHabPre` | Órdenes de Compra (OC) |
| **Carga Archivo Trazabilidad OC** | `getMasiveTrazabilidadRPA` | Órdenes de Compra (OC) |
| **Dashboard Gestion OC** | `getDashboardVarios` | Órdenes de Compra (OC) |
| **Gestion Masiva de Orden Compra CAPEX** | `upMasiCreOcMen` | Órdenes de Compra (OC) |
| **Gestion de OC Opex - Clientes Externos** | `regCASolOpex` | Órdenes de Compra (OC) |
| **Porcentaje de OC** | `Porcentaje/main` | Órdenes de Compra (OC) |

#### 🔹 `147` - `AUDITORIA_CONSULTOR` (1 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Gestion de Obra** | `pqt_consulta` | Gestión de Obras e Itemplan |

#### 🔹 `161` - `SEGOPE_SOD_ANALISTA` (1 permisos)

| Módulo Funcional | Ruta HTTP (`route`) | Categoría |
|:---|:---|:---|
| **Administracion de usuarios** | `getAdmUsuario` | Seguridad, Usuarios y Auditoría |

---

## 👥 4. Mapeo de Gobernanza y Actores de Negocio (Swimlanes vs Perfiles Técnicos)

Para asegurar la estricta alineación entre la especificación de procesos de negocio (`02_contexto/flujos/fija/`), los diagramas BPMN y el backend de seguridad, se define la siguiente correspondencia entre **Actores Funcionales** y sus **Perfiles Técnicos RBAC**:

| Actor / Rol Funcional (BPMN / Swimlane) | Perfil Técnico Oficial | Scope JWT Requerido | Responsabilidad Clave en el Proceso |
|:---|:---|:---:|:---|
| **Gestor de Integratel (Obras Públicas)** | `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` | `fija:op:gestor` | Registro de Itemplan OP Madre e Hijos, validación técnica de diseño y registro de observaciones (`banIMadreVali`, `banIMadreObs`, `getRegItemOp`). |
| **Gestor de Integratel (Planta Interna - PIN)** | `TERRITORIO_INGENIERIA_PIN_GESTOR` | `fija:pin:gestor` | Registro y validación técnica de obras de Planta Interna y estaciones (`regindPI`, `aprobInterna`, `bandejaCotizacion`). |
| **Gestor de Integratel (B2B / Sisegos)** | `TERRITORIO_INGENIERIA_SISEGOS_GESTOR` | `fija:sisego:gestor` | Cotización, validación y control de excesos de proyectos B2B Sisegos (`getBandejaCotizacionIndividual`, `valCoti`, `mControlExceso`). |
| **Gestor de Integratel (Vertical)** | `TERRITORIO_INGENIERIA_VERTICAL_GESTOR` | `fija:cv:gestor` | Registro masivo y validación de cotizaciones de Edificios / Crecimiento Vertical (`getRegCvMasivo`, `CV/Cotizaciones/masivo`). |
| **Gestor de Redes** | `DESPLIEGUE_REDES_GESTOR` | `fija:redes:gestor` | Control integral de redes, registro PIN, gestión de VR y trámite de Órdenes de Compra Capex (`createOC`, `getSolicitudVR`). |
| **Gestor O&M** | `OYM_CENTROLIMA_GESTOR` / `OYM_NORORIENTE_GESTOR` | `fija:oym:gestor` | Atención y registro de Itemplan de Operación y Mantenimiento (`getRegistrarItemOim`, `baVaPoPqt`). |
| **Contratista / EECC (Ingeniería y Obras)** | `TERRITORIO_INGENIERIA_CONTRATAS` | `fija:eecc:operador` | Carga de entregables, formularios de obra (Diseño, Licencia, Obra, Pre-Liquidado, Terminado) y firma de actas de cuadrilla. |
| **Contratista / EECC (Redes / Despliegue)** | `DESPLIEGUE_REDES_CONTRATAS` | `fija:eecc:redes` | Registro de Itemplan de despliegue y firma digital de actas Capex/Opex (`pqt_regindpo`, `getBandejaPdtActa`). |
| **Supervisor de Territorio / O&M** | `TERRITORIO_PEX_SUPERVISOR` / `OYM_SUPERVISOR` | `fija:supervisor` | Inspección física, revisión de análisis económico y firma electrónica de actas de campo (`getBandejaPdtActa`). |
| **Jefe de Área TDP (Aprobador Nivel 3)** | `TERRITORIO_INGENIERIA_JEFE`, `DESPLIEGUE_REDES_JEFE`, `OYM_JEFE` | `fija:jefe:aprobador` | Aprobación ejecutiva de POs, asignación presupuestal, atención de quiebres y firma digital de actas OPEX/CAPEX. |
| **Gerente de Área TDP (Aprobador Nivel 4)** | `TERRITORIO_GERENTE`, `DESPLIEGUE_GERENTE`, `OYM_GERENTE` | `fija:gerente:aprobador` | Visado gerencial final de actas de certificación de alto monto y autorizaciones estratégicas de despliegue. |
| **Controlador de Planificación** | `PLANESTRATEGICA_CONTROLADOR` | `fija:plan:control` | Habilitación presupuestal, gestión masiva de OC Capex/Opex y control central de la situación de obras (`banSolHabPre`, `upMasiCreOcMen`). |
| **Robot RPA Automatizador** | `PLANESTRATEGICA_RPA` | `fija:bot:rpa` | Ingesta y tramitación masiva de órdenes de compra automáticas y actas (`upMasiOcMen`, `createOC`, `mCreacionOCItemplan`). |
| **Administrador de Seguridad & SoD** | `SEGOPE_SOD_ANALISTA` | `fija:security:sod` | Auditoría de perfiles, segregación de funciones y administración central de usuarios (`getAdmUsuario`). |
| **Soporte TI / Super-Usuario Operativo** | `TI_SOPORTE` / `DESPLIEGUE_SOPORTE` | `fija:admin:soporte` | Soporte transversal de incidencias, corrección de tramas, cambio de números de certificación y soporte operativo nivel 2. |

---

## ⚖️ 5. Reglas de Invarianza y Políticas de Seguridad (RBAC / SoD)

### 5.1. Segregación Estricta de Funciones (Segregation of Duties - SoD)
1. **Separación de Ejecutor vs Validador:** Los perfiles de contratas (`..._CONTRATAS`) bajo ninguna circunstancia pueden tener asignadas bandejas de aprobación o validación oficial (`liqui`, `preAprob`, `banIMadreVali`, `valCoti`). Su alcance está restringido al registro, carga de evidencias técnicas y firma de actas de entrega.
2. **Separación de Solicitante vs Aprobador de OC:** El rol que registra la solicitud de OC (`createOC`) o VR (`getSolicitudVR`) no puede auto-aprobar la habilitación presupuestal (`banSolHabPre`), la cual requiere el perfil de `PLANESTRATEGICA_CONTROLADOR` o Jefatura autorizada.
3. **Flujo Escalonado de Firmas Digitales (Actas Capex / Opex):**
   - **Nivel 1 (Firma Contrata):** `..._CONTRATAS` / `JEFE DE OBRA EECC`.
   - **Nivel 2 (Firma Supervisor):** `TERRITORIO_PEX_SUPERVISOR` / `OYM_SUPERVISOR`.
   - **Nivel 3 (Firma Jefatura TDP):** `..._JEFE` (Aprobación técnica de certificación).
   - **Nivel 4 (Firma Gerencial TDP):** `..._GERENTE` (Requerido obligatoriamente si el importe de la obra supera el umbral presupuestal de jefatura).

### 5.2. Política de Restricción Geográfica (`zona=true`)
- Las rutas marcadas con el parámetro `?zona=true` (ej. `pqt_regindpo?zona=true`, `regindPI?zona=true`, `getRegistrarItemOim?zona=true`, `getRegItemOp?zona=true`) están reservadas exclusivamente para roles con alcance nacional o soporte central (`TI_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`).
- Los gestores territoriales (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_PEX_GESTOR`, etc.) deben acceder a las versiones estándar sin el parámetro, donde el backend de Spring Boot 3 inyecta obligatoriamente el filtro de la jefatura zonal (`cod_jefatura` / `id_zona`) extraído directamente de los claims del token JWT del usuario.

### 5.3. Criterio de Inactivación y Deprecación del Sistema Legado
- Los perfiles catalogados como `Tipo: Antiguo` (ej. `ADMINISTRADOR`, `CAP`, `TELEFONICA`, `DISENO`, `GESTOR VIP`, etc.) se encuentran formalmente en estado `INACTIVO`.
- **Prohibición de Uso en el Backend Moderno:** Ningún nuevo microservicio REST o endpoint OpenAPI en AWS debe validar o aceptar roles del catálogo legado. La seguridad se gestiona exclusivamente a través de los 59 perfiles activos (`Tipo: Nuevo`), mitigando vulnerabilidades históricas de sobre-privilegios (`God Mode`).

---
*Documento generado automáticamente y sincronizado con la base de datos de Plan de Obras y la matriz auditada `permisos_perfil.txt`.*