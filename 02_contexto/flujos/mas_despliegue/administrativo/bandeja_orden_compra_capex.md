---
flow_id: "FLUJO-MAS-ADM-OC-CAPEX"
name: "Flujo Administrativo: Bandeja Gestión Orden de Compra CAPEX"
domain: "mas_despliegue"
subdomain: "administrativo"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-134"
  child_stories:
    - "HU-MAS-021"
    - "HU-MAS-022"
    - "HU-MAS-023"
    - "HU-MAS-024"
    - "HU-MAS-025"
    - "HU-MAS-026"
    - "HU-MAS-027"
    - "HU-MAS-028"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "createOC"
  permission_db_id: 256
  controller: "controllers/cf_certificacion/C_creacion_oc.php"
  view: "views/vf_certificacion/v_creacion_oc.php"
  module_js: "public/js/js_certificacion/jsCreacionOC.js"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-MAS-003"
  - "RN-MAS-006"
  - "RN-MAS-008"
  - "RN-MAS-016"
  - "RN-MAS-023"
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-GLO-003"
---

# Flujo Administrativo: Bandeja Gestión Orden de Compra CAPEX (`/createOC`)

> **Identificador:** `FLUJO-MAS-ADM-OC-CAPEX`  
> **Propósito Operativo:** Consola unificada de supervisión, auditoría de partidas, conciliación de costos SAP, certificación contable y resolución administrativa de solicitudes de Orden de Compra financiadas bajo gasto de capital (CAPEX) para proyectos de Más Despliegue.  
> **Ruta Legacy de Acceso:** `/createOC` (Permiso DB: `256` - Bandeja Orden Compra CAPEX, Módulo Padre: `308` - Orden De Compra)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Administrativo / Certificación  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Gobernar de forma centralizada la supervisión analítica, la auditoría técnica de partidas valorizadas, la conciliación de montos financieros y el despacho resolutivo de las solicitudes de Orden de Compra (OC) generadas en el ciclo de vida de obras de Más Despliegue bajo financiamiento de capital (**CAPEX**).

El módulo centraliza las operaciones registradas sobre la entidad `solicitud_orden_compra` y sus ítems vinculados (`itemplan_x_solicitud_oc`), permitiendo al Gestor de Despliegue y al Administrador de OC:
1. **Consulta y Filtrado Multicriterio con Gobernanza RBAC B2B:** Segmentar solicitudes por Estado, Promotor (con restricción estricta para cuentas corporativas B2B), Gerencia, Código de Solicitud y Código Itemplan.
2. **Auditoría Técnica y Económica:** Inspeccionar el detalle estructural de la obra (WBS PEP 2, estación matriz, contratista) y el desglose partida por partida de las Purchase Orders (POs) de mano de obra asociadas.
3. **Gestión Documental y Evidencias en AWS S3:** Inspeccionar repositorios fotográficos y descargables técnicos de sustentación de obra en Amazon S3.
4. **Resolución Transaccional según Tipología de Solicitud:**
   - **CREACIÓN OC (`tipo_solicitud = 1`):** Redirección operativa a la consola de carga y asignación de OC, Cesta y Posición (`/reSolOc`).
   - **EDICIÓN OC (`tipo_solicitud = 2`):** Validación financiera e imputación del Costo SAP conciliado, verificando la tolerancia económica frente al monto liquidado.
   - **CERTIFICACIÓN OC (`tipo_solicitud = 3`):** Registro del Código Oficial de Certificación contable y consulta/descarga del Acta de Certificación formal en PDF suscrita por los firmantes jerárquicos.
   - **ANULACIÓN POS. OC (`tipo_solicitud = 4`):** Confirmación y ejecución de la baja de posiciones de compra en SAP y liberación del expediente.
5. **Gobierno de Quiebres Presupuestales:** Suspender solicitudes con insuficiencia de saldo en la bolsa PEP 2 o con incidencias insubsanables en campo, derivándolas con motivo tipificado a la **Bandeja de Quiebres Capex**.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Actividad Operativa / Fase | Gestor Integratel (TDP) | Administrador OC / Validador | Analista GETEC (Finanzas) | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Filtrado y Consulta en Bandeja con RBAC B2B** | **A / R** | **A / R** | I | **S** (Aplica Filtros RBAC) |
| **2. Auditoría de Detalle (Obra y Desglose de POs)** | C | **A / R** | I | **R** (Renderiza Datasets) |
| **3. Validación de Edición de OC y Conciliación Costo SAP** | I | **A / R** | C | **R** (Verifica Tolerancia y Persiste) |
| **4. Certificación de Solicitud y Asignación de Código** | I | **A / R** | C | **R** (Actualiza Estado y Acta) |
| **5. Validación de Anulación de Posición OC** | I | **A / R** | I | **R** (Actualiza Estados) |
| **6. Derivación y Suspensión a Quiebre Presupuestal** | **A / R** | **A / R** | I | **R** (Transita a Quiebre Capex) |
| **7. Descarga de Evidencias AWS S3 y Archivos de OC** | I | **A / R** | I | **S** (Entrega Archivos / ZIP) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Contextualización de Bandeja"]
        start_node(["🟢 Inicio: Acceso a /createOC"]) --> check_auth{"❓ ¿Sesión Activa y Permiso 256?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login / Bloqueo"]
        check_auth -- "Sí" --> load_console["📋 Desplegar Consola con Filtros de Cabecera"]
        load_console --> apply_filters["📝 Configurar Filtros: Estado, Promotor (RBAC), Gerencia, Solicitud, Itemplan"]
        apply_filters --> click_consultar["👆 Clic en 'CONSULTAR' (/filtrarTablaCOC)"]
        click_consultar --> render_grid["📊 Desplegar Grilla Principal de Solicitudes"]
    end

    render_grid --> choose_action{"❓ ¿Acción Operativa sobre la Fila?"}

    subgraph S2 ["2. Operaciones de Auditoría y Consulta (Transversales)"]
        choose_action -- "Ver Detalle (Lupa)" --> open_detail_modal["🪟 Abrir Modal #modalCertificarHG (/getPtrByHGestionOC)"]
        open_detail_modal --> inspect_tabs["📋 Inspeccionar Tabs: DETALLE OBRA y DETALLE PO"]
        inspect_tabs --> close_detail["Cerrar Modal"]

        choose_action -- "Ver Evidencias (Carpeta)" --> open_aws_modal["🪟 Abrir Modal #modalEvidenciaAws (/tablaEvidenciaAws)"]
        open_aws_modal --> inspect_photos["📋 Inspeccionar y Descargar Fotos / Archivos de Sustento"]
        inspect_photos --> close_aws["Cerrar Modal"]

        choose_action -- "Ver Sustento Exceso" --> show_comment["🪟 Desplegar Justificación de Variación Presupuestal"]
        show_comment --> close_comment["Cerrar Diálogo"]

        choose_action -- "Descargar Archivo OC" --> download_oc["📥 Descargar PDF de OC Emitido"]
        choose_action -- "Descargar Cancelación" --> download_cancel["💼 Descargar Sustento de Solicitud Cancelada"]
    end

    subgraph S3 ["3. Operaciones Transaccionales (Estado PENDIENTE)"]
        choose_action -- "Creación OC (Reloj)" --> nav_resol["🧭 Redirección a Consola de Asignación (/reSolOc)"]

        choose_action -- "Edición OC (Check)" --> prompt_costo_sap["📝 Ingresar Costo SAP en Diálogo"]
        prompt_costo_sap --> submit_edicion["👆 Confirmar Validación (/valSolEdiOC)"]
        submit_edicion --> check_tolerancia{"❓ ¿Diferencia con Web PO <= S/ 1.00?"}
        check_tolerancia -- "No" --> err_tolerancia["⚠️ Excepción MSG-MAS-ADM-002: Diferencia supera tolerancia"]
        err_tolerancia --> prompt_costo_sap
        check_tolerancia -- "Sí" --> save_edicion["💾 Actualizar Montos y Transitar Solicitud a ATENDIDO"]

        choose_action -- "Certificación OC (Dinero)" --> open_cert_modal["🪟 Abrir Modal #modalCertifica"]
        open_cert_modal --> input_cod_cert["📝 Ingresar Código Oficial de Certificación"]
        input_cod_cert --> submit_cert["👆 Confirmar Certificación (/certificarSolicitudOc)"]
        submit_cert --> save_cert["💾 Persistir Código y Transitar Solicitud a ATENDIDO"]

        choose_action -- "Descargar Acta PDF" --> download_acta["📄 Abrir / Descargar Acta de Certificación (/getActaCertificacion)"]

        choose_action -- "Anulación OC (Maletín)" --> confirm_anulacion["⚠️ Modal de Confirmación de Anulación"]
        confirm_anulacion --> submit_anula["👆 Confirmar Baja (/validarAnulacionOc)"]
        submit_anula --> save_anula["💾 Registrar Anulación en BD y Transitar Solicitud a ATENDIDO"]

        choose_action -- "Desviar a Quiebre (X)" --> open_quiebre_modal["🪟 Abrir Modal #modaldQuiebre (/openModalQuiebreSolOc)"]
        open_quiebre_modal --> input_quiebre["📝 Seleccionar Motivo y Redactar Comentario"]
        input_quiebre --> submit_quiebre["👆 Confirmar Quiebre (/enviarQuiebreSolOc)"]
        submit_quiebre --> validate_quiebre{"❓ ¿Motivo y Comentario Completos?"}
        validate_quiebre -- "No" --> err_quiebre["⚠️ Excepción MSG-MAS-ADM-004 / MSG-MAS-ADM-005"]
        err_quiebre --> input_quiebre
        validate_quiebre -- "Sí" --> save_quiebre["💾 Transitar Obra a Quiebre Capex y Registrar Auditoría"]
    end

    save_edicion --> refresh_view["🔄 Actualizar Registro en Grilla"]
    save_cert --> refresh_view
    save_anula --> refresh_view
    save_quiebre --> refresh_view
    close_detail --> refresh_view
    close_aws --> refresh_view
    close_comment --> refresh_view

    refresh_view --> end_node(["🔴 Fin: Operación de Solicitud Concluida"])
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor / Administrador OC
    participant UI as Consola Web (/createOC)
    participant Core as Backend HubLean (C_creacion_oc)
    participant Model as Modelo BD (m_creacion_oc / m_utils)
    participant DB as Repositorio Base de Datos (MySQL / Aurora)
    participant S3 as Repositorio Amazon S3

    Note over Gestor,UI: 1. Consulta y Filtrado Multicriterio
    Gestor->>UI: 1. Accede a /createOC con sesión activa
    UI->>Core: 2. Validar permiso DB ID 256 y rol B2B
    Core->>Model: 3. Consultar catálogos (Gerencias, Promotores filtrados)
    Model-->>Core: 4. Retornar catálogos maestros
    Core-->>UI: 5. Renderizar vista v_creacion_oc
    Gestor->>UI: 6. Selecciona filtros y pulsa "CONSULTAR"
    UI->>Core: 7. POST /filtrarTablaCOC (estado, promotores, gerencia, solicitud, itemplan)
    Core->>Model: 8. m_creacion_oc::getBandejaSolOC(filtros)
    Model->>DB: 9. SELECT sobre solicitud_orden_compra, planobra, itemplan_x_solicitud_oc
    DB-->>Model: 10. Dataset de solicitudes
    Model-->>Core: 11. Retorna lista consolidada
    Core-->>UI: 12. Renderiza grilla principal de solicitudes

    alt Caso A: Auditoría de Detalle de Obra y POs
        Gestor->>UI: 13a. Clic en Lupa de una solicitud
        UI->>Core: 14a. POST /getPtrByHGestionOC (codigo_solicitud)
        Core->>Model: 15a. getPtrsByHojaGestion() + getDetallePoTransp()
        Model->>DB: 16a. Consultar planobra, partidas, ptr_x_actividades_x_zonal
        DB-->>Model: 17a. Retorna datos de obra y líneas de POs
        Core-->>UI: 18a. Retorna HTML renderizado de pestañas DETALLE OBRA y DETALLE PO
        UI-->>Gestor: 19a. Despliega modal #modalCertificarHG

    else Caso B: Validación de Edición de OC (Conciliación Costo SAP)
        Gestor->>UI: 13b. Clic en Icono Check de solicitud de Edición
        UI-->>Gestor: 14b. Despliega diálogo de captura de Costo SAP
        Gestor->>UI: 15b. Ingresa valor de Costo SAP y confirma
        UI->>Core: 16b. POST /valSolEdiOC (txtOC, costoSap)
        Core->>Core: 17b. Validar |costoSap - costoWebPo| <= S/ 1.00 (RN-MAS-006)
        Core->>Model: 18b. trans_begin() -> update_solicitud_ocV2() + actualizarMontoSap()
        Model->>DB: 19b. UPDATE solicitud_orden_compra (estado = 2) y planobra (costo_sap)
        DB-->>Model: 20b. Transacción exitosa (commit)
        Core-->>UI: 21b. Retorna confirmación OK y refresca fila
        UI-->>Gestor: 22b. Notifica actualización y transita a ATENDIDO

    else Caso C: Certificación de Solicitud de OC
        Gestor->>UI: 13c. Clic en Icono Dinero de solicitud de Certificación
        UI-->>Gestor: 14c. Despliega modal #modalCertifica
        Gestor->>UI: 15c. Ingresa Código Oficial de Certificación
        UI->>Core: 16c. POST /certificarSolicitudOc (codigo_solicitud, codigo_certifica)
        Core->>Model: 17c. trans_begin() -> update_solicitud_oc_certi()
        Model->>DB: 18c. UPDATE solicitud_orden_compra (estado = 2, nro_certificacion)
        DB-->>Model: 19c. Transacción exitosa (commit)
        Core-->>UI: 20c. Retorna estado OK
        UI-->>Gestor: 21c. Notifica certificación y actualiza grilla

    else Caso D: Derivación a Quiebre Presupuestal Capex
        Gestor->>UI: 13d. Clic en Icono X (Suspender / Quiebre)
        UI->>Core: 14d. POST /openModalQuiebreSolOc
        Core-->>UI: 15d. Retorna catálogo de motivos de quiebre
        UI-->>Gestor: 16d. Despliega modal #modaldQuiebre
        Gestor->>UI: 17d. Selecciona Motivo, redacta justificación y confirma
        UI->>Core: 18d. POST /enviarQuiebreSolOc (codigoSolicitud, idMotivo, comentario, itemplan)
        Core->>Model: 19d. updatePlanObraQuiebre() + insertLogBandejaQuiebre()
        Model->>DB: 20d. UPDATE planobra (idMotivoQuiebre, comentarioQuiebre) e INSERT log_bandeja_quiebre
        DB-->>Model: 21d. Confirmación OK
        Core-->>UI: 22d. Notifica envío a Quiebre Capex
        UI-->>Gestor: 23d. Remueve o actualiza solicitud en bandeja

    else Caso E: Descarga de Evidencias en AWS S3
        Gestor->>UI: 13e. Clic en Icono Carpeta de evidencias
        UI->>Core: 14e. POST /tablaEvidenciaAws (itemplan)
        Core->>S3: 15e. Consultar buckets y rutas prefijadas de evidencias
        S3-->>Core: 16e. Retorna metadatos y URLs de descarga
        Core-->>UI: 17e. Renderiza grilla interactiva en modal #modalEvidenciaAws
        UI-->>Gestor: 18e. Permite visualización y descarga directa
    end
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Filtros y Controles Superiores de Cabecera
| Componente UI | Identificador DOM / Name | Tipo Funcional | Opciones / Valores Admisibles | Comportamiento y Validación |
|---|---|---|---|---|
| **Estado** | `#selectEstado` | Select Dropdown | • `Todos` (vacío - sin filtro)<br>• `1: PENDIENTE`<br>• `2: ATENDIDO`<br>• `3: CANCELADO`<br>• `4: EN ESPERA DE EDICION`<br>• `5: EN ESPERA DE ACTA` | Filtra el campo `so.estado`. Opcional para consultar. |
| **Promotores** | `#selectPromotores` | Select Múltiple | Catálogo de promotores (`M_promotores`) | Gobernanza RBAC (`RN-GLO-003`):<br>• Si usuario tiene `VIEW_ONLY_B2B`: bloqueado en id B2B.<br>• Si tiene `VIEW_ALL_DATA_EXCEPT_B2B`: excluye id B2B.<br>• General: selección múltiple libre. |
| **Gerencia** | `#selectGerencia` | Select Dropdown | Catálogo de gerencias activas (`M_gerencia`) | Filtra por ID de gerencia responsable de la obra. |
| **Código de Solicitud** | `#txtSolicitud` | Input Texto | Formato correlativo anual: `YYYY-MM-XXXXX` (13 caracteres) | Búsqueda por coincidencia sobre `so.codigo_solicitud`. |
| **Itemplan** | `#txtItemplan` | Input Texto | Alfanumérico estándar (16 caracteres, ej: `26-4220000002`) | Búsqueda por coincidencia exacta sobre `po.itemplan`. |
| **Botón CONSULTAR** | Botón `onclick` | Botón Acción | Texto: "CONSULTAR" | Invoca `filtrarTablaHG()`, ejecutando POST a `/filtrarTablaCOC` y repintando `#contTabla`. |
| **Buscador Grilla** | DataTables Search | Input Texto | Filtrado en memoria client-side | Búsqueda instantánea sobre todas las columnas de la tabla. |

### 3.2 Grilla Principal de Solicitudes (`#contTabla` / `data-table`)
| Columna | Etiqueta UI | Tipo de Dato | Origen / Regla |
|---|---|---|---|
| **Acción** | `<th>` (Sin etiqueta) | Botones de Icono | Columna de botones de interacción según tupla `(estado, tipo_solicitud)`. |
| **Solicitud** | `SOLICITUD` | Alfanumérico | Código unívoco de la solicitud (`so.codigo_solicitud`). |
| **Fecha Creación** | `FECHA CREACION` | Fecha / Timestamp | Fecha de alta de la solicitud (`so.fecha_creacion`). |
| **Itemplan** | `ITEMPLAN` | Alfanumérico | Código de la obra vinculada (`po.itemplan`). |
| **Transacción** | `TRANSACCION` | Texto | Tipología: `CREACION OC`, `EDICION OC`, `CERTIFICACION OC`, `ANULACION POS. OC`. |
| **Estado** | `ESTADO` | Texto | Condición de la solicitud: `PENDIENTE`, `ATENDIDO`, `CANCELADO`, `EN ESPERA DE EDICION`, `EN ESPERA DE ACTA`. |
| **Promotor** | `PROMOTOR` | Texto | Nombre del promotor asignado a la obra (`pro.nom_promotor`). |
| **Gerencia** | `GERENCIA` | Texto | Denominación de la gerencia responsable (`g.gerenciaDesc`). |
| **Proyecto** | `PROYECTO` | Texto | Nombre descriptivo del proyecto macro (`p.proyectoDesc`). |
| **Subproyecto** | `SUBPROYECTO` | Texto | Nombre del subproyecto específico (`sp.subProyectoDesc`). |
| **EECC** | `EECC` | Texto | Contratista adjudicada (`e.empresaColabDesc`). |
| **Contrato Padre** | `CONTRATO PADRE` | Texto | Alias del contrato contractual marco (`con.alias`). |
| **PEP 2** | `PEP 2` | Alfanumérico | Código elemento WBS presupuestal nivel 2. |
| **Cesta** | `CESTA` | Alfanumérico | Código agrupador de compra generado en SAP. |
| **OC** | `OC` | Alfanumérico | Número de Orden de Compra oficial de SAP. |
| **Importe Total** | `IMPORTE TOTAL` | Moneda | Sumatoria de mano de obra cotizada/liquidada (`costo_total`). |
| **Importe SAP** | `IMPORTE SAP` | Moneda | Monto registrado y conciliado en SAP ERP (`costo_sap`). |
| **Nro. Cert.** | `NRO. CERT` | Alfanumérico | Número correlativo oficial de certificación emitido. |
| **Gestor** | `GESTOR` | Texto | Nombre completo del gestor de red responsable. |
| **Usuario Validador**| `USUARIO VALIDADOR` | Texto | Identidad del usuario que validó la transacción. |
| **Fecha Validación**| `FECHA VALIDACION` | Timestamp | Marca temporal de la resolución aprobatoria. |

### 3.3 Modales Transaccionales y Paneles de Inspección
| Componente Modal | Identificador DOM | Elementos y Campos Internos | Comportamiento y Validación |
|---|---|---|---|
| **Modal Detalle de Solicitud** | `#modalCertificarHG` | • Tab `DETALLE OBRA` (`#contTablaSiom`)<br>• Tab `DETALLE PO` (`#conTablaDetallePO` / `#tb_detalle_po`) | Invoca `/getPtrByHGestionOC`. Desglosa partidas, baremos, costos unitarios, cantidades iniciales y finales, y motivos de cancelación si existen. |
| **Modal de Evidencias AWS** | `#modalEvidenciaAws` | • Grilla de archivos fotográficos y técnicos<br>• Botón de descarga individual y masiva ZIP | Invoca `/tablaEvidenciaAws`. Permite auditar sustentos fotográficos alojados en Amazon S3. |
| **Modal Certificación OC** | `#modalCertifica` | • Input `#codCertificacion`<br>• Botón `#btnSaveCert` | Exige código numérico/alfanumérico no vacío. Invoca POST a `/certificarSolicitudOc`. |
| **Modal Derivación Quiebre** | `#modaldQuiebre` | • Select `#contCmbMotivo`<br>• Textarea `#txtComentario`<br>• Botón de confirmación | Invoca `/openModalQuiebreSolOc` para poblar motivos. Exige selección de motivo y justificación obligatoria. Invoca `/enviarQuiebreSolOc`. |
| **Diálogo Conciliación Costo SAP** | Diálogo Modal SweetAlert | • Input `#costoSap`<br>• Botón "Aceptar" / "Cancelar" | Requiere valor numérico positivo. Valida que la diferencia con el costo de Web PO sea $\le \text{S/ } 1.00$ (`RN-MAS-006`). Invoca `/valSolEdiOC`. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Omisión de ingreso de Costo SAP o formato no numérico | `MSG-MAS-ADM-001` | `Debe ingresar el costo correctamente. / Debe ingresar el costo sap` | ADMINISTRADOR OC | Bloqueo de confirmación en modal de edición | "Debe ingresar el costo correctamente." |
| Diferencia entre Costo SAP y costo Web PO excede tolerancia de S/ 1.00 | `MSG-MAS-ADM-002` | `LA DIFERENCIA DEL COSTO SAP SUPERA A 1 AL DE LA WEB PO.` | ADMINISTRADOR OC / GETEC | Bloqueo de persistencia e impedimento de actualización | "LA DIFERENCIA DEL COSTO SAP SUPERA A 1 AL DE LA WEB PO." |
| Expiración de sesión de usuario autenticado | `MSG-MAS-ADM-003` | `Su sesion a terminado, Refresque la pantalla y vuelva a iniciar Sesion.` | SEGURIDAD / RBAC | Redirección inmediata a pantalla de autenticación | "Su sesión ha terminado. Refresque la pantalla y vuelva a iniciar sesión." |
| Intento de derivar a quiebre sin redactar justificación | `MSG-MAS-ADM-004` | `Debe ingresar un comentario` | GESTOR INTEGRATEL | Bloqueo de modal `#modaldQuiebre` | "Debe ingresar un comentario" |
| Intento de derivar a quiebre sin seleccionar motivo de catálogo | `MSG-MAS-ADM-005` | `Debe seleccionar un motivo` | GESTOR INTEGRATEL | Bloqueo de modal `#modaldQuiebre` | "Debe seleccionar un motivo" |
| Intento de rechazo en proyectos con política de no-rechazo activa | `MSG-MAS-ADM-006` | `HUBLEAN NO PERMITE RECHAZAR, COORDINAR CON EL ADMINISTRADOR DEL SISTEMA.` | ADMINISTRADOR HUBLEAN | Bloqueo de acción y notificación directiva | "HUBLEAN NO PERMITE RECHAZAR, COORDINAR CON EL ADMINISTRADOR DEL SISTEMA." |
| Inconsistencia de base de datos por solicitud sin Itemplan asociado | `MSG-MAS-ADM-007` | `error interno, no cuenta con itemplan` | SOPORTE HUBLEAN | Aborto de transacción y registro de error de integridad | "Error interno: la solicitud no cuenta con Itemplan asociado." |
| Error al validar código de desmontaje en certificación | `MSG-MAS-ADM-008` | `error al enviar el codigo de desmontaje, verificar.` | OPERACIONES / DESMONTAJE | Interrupción de transacción de certificación | "Error al enviar el código de desmontaje, verificar." |
| Identificador de solicitud / Hoja de Gestión no válido al consultar detalle | `MSG-MAS-ADM-009` | `ERROR Hoja Gestion No valido.` | SOPORTE HUBLEAN | Cierre de petición y advertencia en consola | "Hoja de Gestión o Solicitud no válida." |
| Solicitud sin disponibilidad presupuestal en bolsa PEP 2 | `MSG-MAS-ADM-010` | `alertaSinPresupuestoCerti()` | GETEC / PRESUPUESTO | Notificación preventiva y bloqueo de botón de certificación | "La solicitud no cuenta con saldo presupuestal suficiente para procesar la transacción." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-003` (Identificador Único y Trazabilidad de Solicitud de OC):** Toda solicitud de orden de compra debe contar con código correlativo único anual (`YYYY-MM-XXXXX`) y relacionar estrictamente un único Itemplan base.
* **`RN-MAS-006` (Disparo Condicional de Solicitud de Edición y Conciliación de Costo SAP):** Si el monto final validado difiere del monto inicial de la OC, se genera una solicitud de Edición de OC. Al validar dicha edición en esta bandeja, el operador debe registrar el Costo SAP oficial, el cual no puede diferir en más de $\text{S/ } 1.00$ respecto del costo liquidado en Web PO:
  $$|\text{Costo SAP} - \text{Costo Web PO}| \le 1.00$$
* **`RN-MAS-008` (Sincronización de Edición y Firmas para Habilitar Certificación):** Una solicitud de tipo Certificación OC (`tipo_solicitud = 3`) solo puede ser procesada y certificada si el 100% de los firmantes configurados en el subproyecto han emitido su firma digital aprobatoria en el Acta de Certificación (`idEstadoFirma = 5`).
* **`RN-MAS-016` (Posición Fija Ordinal 1 en Subproyectos Parametrizados):** En solicitudes de creación de OC para subproyectos con forzado de posición, la asignación de posiciones de compra debe fijarse en `posicion = 1`.
* **`RN-MAS-023` (Control de Techo Presupuestal PEP 2 y Derivación Mandatoria a Quiebres):** Si la validación evidencia saldo presupuestal insuficiente en la bolsa PEP 2 asignada, la solicitud no puede cerrarse y debe derivarse obligatoriamente a la **Bandeja de Quiebres Capex**.
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda resolución de edición, certificación, anulación o desvío a quiebre debe persistir de forma atómica el identificador de usuario (`usuario_valida`), marca de tiempo (`fecha_valida`) y los valores transaccionales anteriores y nuevos.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** Dos administradores no pueden procesar concurrentemente la misma solicitud de OC; la primera transacción aprobada bloquea y finaliza el registro para las consultas subsecuentes.
* **`RN-GLO-003` (Gobernanza de Acceso RBAC para Promotores B2B):**
  - Usuarios con privilegio `VIEW_ONLY_B2B` solo tienen autorización para consultar y operar solicitudes vinculadas al promotor B2B.
  - Usuarios con privilegio `VIEW_ALL_DATA_EXCEPT_B2B` tienen expresamente bloqueado el acceso a obras y solicitudes del promotor B2B.

---

## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Filtrado Multicriterio con Gobernanza RBAC B2B
* **Propósito Operativo:** Permitir al Gestor o Administrador de OC segmentar y consultar el universo de solicitudes de compra Capex aplicando filtros combinados y respetando las restricciones de visibilidad corporativa B2B.
* **Criterios de Entrada (Filtros):** `selectEstado`, `selectPromotores` (array), `selectGerencia`, `txtSolicitud`, `txtItemplan`.
* **Lógica de Decisión y Reglas de Negocio:** Evaluar los privilegios de sesión del usuario (`VIEW_ONLY_B2B` vs `VIEW_ALL_DATA_EXCEPT_B2B`). Construir la consulta SQL dinámica sobre `solicitud_orden_compra` enlazada con `planobra`, `subproyecto` y `promotor`. Retornar el dataset ordenado descendentemente por código de solicitud.
* **Resultado y Efecto de Negocio:** Renderizado dinámico de la grilla principal con las columnas de auditoría financiera y operativa.
* 📌 *Traza Legacy de Verificación:* Endpoint `/filtrarTablaCOC` -> `C_creacion_oc::filtrarTabaCOC()`.

#### Capacidad 2: Auditoría Integral de Detalle de Obra y Purchase Orders (POs)
* **Propósito Operativo:** Desplegar en un modal interactivo de dos pestañas la información estructural de la obra y el listado pormenorizado de partidas de mano de obra valorizadas de las POs vinculadas.
* **Criterios de Entrada:** `codigo_solicitud`.
* **Lógica de Decisión y Reglas de Negocio:** Consultar `getPtrsByHojaGestion()` para datos de obra, WBS PEP 2 y contratista. Ejecutar `getDetallePoTransp()` para recuperar las actividades, partidas de baremo, cantidades iniciales y finales, y totales por PO.
* **Resultado y Efecto de Negocio:** Despliegue del modal `#modalCertificarHG` permitiendo al analista corroborar la conformidad técnica antes de validar o certificar.
* 📌 *Traza Legacy de Verificación:* Endpoint `/getPtrByHGestionOC` -> `C_creacion_oc::getPtrsByHojaGestion()`.

#### Capacidad 3: Validación Transaccional de Edición de OC y Conciliación de Costo SAP
* **Propósito Operativo:** Validar la solicitud de Edición de OC registrando el Costo SAP reportado por el ERP, garantizando la consistencia financiera frente al costo liquidado.
* **Criterios de Entrada:** `txtOC` (código de solicitud), `costoSap`.
* **Lógica de Decisión y Reglas de Negocio:** Validar que el `costoSap` sea numérico mayor a cero (`MSG-MAS-ADM-001`). Comparar contra el costo de Web PO; si la diferencia supera S/ 1.00, abortar con excepción `MSG-MAS-ADM-002`. Iniciar transacción atómica (`trans_begin`): actualizar `solicitud_orden_compra` a estado `ATENDIDO` (`2`), actualizar `costo_sap` en `planobra`, y si existía solicitud de certificación en espera (`estado = 4`), habilitarla automáticamente a estado `PENDIENTE` (`1`) (`RN-MAS-008`).
* **Resultado y Efecto de Negocio:** Conciliación formal del valor de obra con SAP y actualización del expediente para habilitar la certificación.
* 📌 *Traza Legacy de Verificación:* Endpoint `/valSolEdiOC` -> `C_creacion_oc::validarSolicitudEdicionOC()`.

#### Capacidad 4: Certificación Operativa de Solicitud con Código de Liquidación
* **Propósito Operativo:** Formalizar la certificación contable de la solicitud de OC mediante la imputación del Código Oficial de Certificación.
* **Criterios de Entrada:** `codigo_solicitud`, `codigo_certifica`.
* **Lógica de Decisión y Reglas de Negocio:** Validar que la solicitud se encuentre en estado `PENDIENTE` y que las firmas digitales del acta se encuentren completas (`idEstadoFirma = 5`). Iniciar transacción: actualizar `solicitud_orden_compra` a `ATENDIDO` (`2`), registrar `nro_certificacion` y usuario validador. En obras con bolsa presupuestal, actualizar la tabla `planobra_bolsa`.
* **Resultado y Efecto de Negocio:** Cierre contable de la orden de compra y pase a la fase de pago a la empresa colaboradora.
* 📌 *Traza Legacy de Verificación:* Endpoint `/certificarSolicitudOc` -> `C_creacion_oc::certificarSolicitudOc()`.

#### Capacidad 5: Validación y Confirmación de Anulación de Posición de OC
* **Propósito Operativo:** Procesar la anulación formal de posiciones de compra solicitadas para una obra, liberando las reservas presupuestarias correspondientes.
* **Criterios de Entrada:** `cod_solicitud`.
* **Lógica de Decisión y Reglas de Negocio:** Validar confirmación de usuario en interfaz. Ejecutar actualización de la solicitud a estado `ATENDIDO` (`2`) con marca de anulación procesada y usuario validador.
* **Resultado y Efecto de Negocio:** Posición de OC anulada formalmente en el sistema y expediente de obra liberado.
* 📌 *Traza Legacy de Verificación:* Endpoint `/validarAnulacionOc` -> `C_creacion_oc::validarAnulacionOc()`.

#### Capacidad 6: Suspensión Presupuestal y Desvío a Bandeja de Quiebres Capex
* **Propósito Operativo:** Suspender una solicitud de OC que presenta inconsistencias técnicas o falta de disponibilidad presupuestal en la PEP 2, derivándola a la célula de Quiebres Capex.
* **Criterios de Entrada:** `codigoSolicitud`, `idMotivo`, `comentario`, `itemplan`.
* **Lógica de Decisión y Reglas de Negocio:** Validar selección obligatoria de motivo (`MSG-MAS-ADM-005`) y comentario (`MSG-MAS-ADM-004`). Verificar si el proyecto admite rechazo (`MSG-MAS-ADM-006`). Actualizar `planobra` asignando `idMotivoQuiebre`, `comentarioQuiebre`, `usuario_rechazo` y `fecha_rechazo`. Insertar registro de trazabilidad en `log_bandeja_quiebre`.
* **Resultado y Efecto de Negocio:** Obra suspendida y enrutada a la Bandeja de Quiebres Capex para gestión presupuestal por Finanzas.
* 📌 *Traza Legacy de Verificación:* Endpoints `/openModalQuiebreSolOc` y `/enviarQuiebreSolOc` -> `C_creacion_oc::enviarQuiebreSolOc()`.

#### Capacidad 7: Visualización y Descarga de Acta de Certificación Firmada en PDF
* **Propósito Operativo:** Generar y descargar el documento PDF del Acta de Certificación consolidada que incluye los datos de liquidación y las firmas digitales suscritas.
* **Criterios de Entrada:** `codigo_solicitud`.
* **Lógica de Decisión y Reglas de Negocio:** Recuperar metadatos de solicitud (`getDataSolicitudPdf`), información del subproyecto, partidas valorizadas (`getPartidasActaDetalle`) y firmas digitales de los 4 niveles jerárquicos (`usuario`). Generar el flujo de bytes del documento PDF mediante la librería de reporte.
* **Resultado y Efecto de Negocio:** Documento probatorio legal y contable generado para archivo y pago a la contrata.
* 📌 *Traza Legacy de Verificación:* Endpoint `/getActaCertificacion` -> `C_creacion_oc::getActaCertificacion()`.

#### Capacidad 8: Exploración y Descarga de Evidencias Técnicas AWS S3
* **Propósito Operativo:** Permitir al auditor de OC revisar las fotografías y documentos probatorios de ejecución de obra cargados en la nube.
* **Criterios de Entrada:** `itemplan`.
* **Lógica de Decisión y Reglas de Negocio:** Consultar `siom_obra_evidencias` y recuperar las rutas prefijadas en Amazon S3. Renderizar el listado en `#modalEvidenciaAws` con enlaces directos autenticados.
* **Resultado y Efecto de Negocio:** Confirmación visual de la existencia física y técnica de los trabajos liquidados.
* 📌 *Traza Legacy de Verificación:* Endpoint `/tablaEvidenciaAws` -> `C_creacion_oc::tablaEvidenciaAws()`.

### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las transacciones resueltas en esta bandeja alimentan de forma directa e indirecta a los siguientes procesos del ecosistema:
1. **Bandeja de Carga Masiva de OC (`/reSolOc`):** Para solicitudes de Creación de OC (`tipo_solicitud = 1`), la bandeja redirige a la interfaz masiva donde GETEC y los analistas cargan las asignaciones de Cestas, Números de OC y Posiciones emitidas por SAP.
2. **Bandeja de Quiebres Capex (`getBandejaPresuOCCapex`):** Las solicitudes suspendidas mediante la Capacidad 6 transicionan de inmediato a esta bandeja especializada, donde la célula de control presupuestal gestiona la ampliación de cupos o reasignación de bolsas PEP.
3. **ERP SAP (Módulos MM / FI):** La validación de edición actualiza el `costo_sap` en el maestro de obra, asegurando la concordancia contable entre HubLean y el balance de compromisos en SAP.
4. **Circuito de Pagos a Empresas Colaboradoras:** El registro del Código de Certificación (Capacidad 4) y la disponibilidad del Acta firmada habilitan a la contrata para emitir la factura electrónica y tramitar la Hoja de Entrada de Servicios (HES) en el portal de proveedores.

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST / BDD)

* **Escenario 1: Conciliación Exitosa de Edición de OC con Costo SAP Válido (Happy Path):**
  * **Dado que** el usuario cuenta con permiso RBAC `256` y visualiza una solicitud de Edición de OC (`tipo_solicitud = 2`) en estado `PENDIENTE` cuyo costo en Web PO es de `S/ 12,500.00`,
  * **Cuando** hace clic en el botón de validar edición, ingresa un Costo SAP de `S/ 12,500.50` (diferencia $\le 1.00$) y presiona "Aceptar",
  * **Entonces** el sistema actualiza la solicitud al estado `ATENDIDO`, persiste el nuevo costo en `planobra` y habilita la solicitud de certificación vinculada que se encontraba en espera de edición.

* **Escenario 2: Bloqueo de Edición de OC por Discrepancia Superior a S/ 1.00:**
  * **Dado que** una solicitud de Edición de OC presenta un costo Web PO de `S/ 10,000.00`,
  * **Cuando** el usuario ingresa un Costo SAP de `S/ 10,005.00` y confirma la acción,
  * **Entonces** el sistema aborta la operación, no persiste cambios y despliega la excepción `"LA DIFERENCIA DEL COSTO SAP SUPERA A 1 AL DE LA WEB PO."` (`MSG-MAS-ADM-002`).

* **Escenario 3: Certificación Conforme de Solicitud con Firmas Completas:**
  * **Dado que** una solicitud de Certificación de OC (`tipo_solicitud = 3`) se encuentra en estado `PENDIENTE` y el Acta cuenta con sus 4 firmas digitales suscritas (`idEstadoFirma = 5`),
  * **Cuando** el usuario ingresa el código de certificación `"CERT-2026-9988"` y confirma en `#modalCertifica`,
  * **Entonces** el sistema transita la solicitud a estado `ATENDIDO`, graba el número de certificación con marca de auditoría y actualiza la fila en la grilla.

* **Escenario 4: Derivación Exitosa a Bandeja de Quiebres Capex:**
  * **Dado que** una solicitud presenta observaciones de saldo presupuestal en su bolsa PEP 2,
  * **Cuando** el gestor hace clic en el icono de quiebre (X), selecciona el motivo `"SIN SALDO PEP"` (`idMotivo = 85`), redacta el sustento `"Bolsa PEP 2 agotada, pendiente ampliación"` y presiona confirmar,
  * **Entonces** el sistema actualiza la obra a estado de quiebre, inserta la auditoría en `log_bandeja_quiebre` y notifica el desvío exitoso a la Bandeja de Quiebres Capex.

* **Escenario 5: Bloqueo por Falta de Comentario en Envío a Quiebre:**
  * **Dado que** el gestor tiene abierto el modal `#modaldQuiebre`,
  * **Cuando** selecciona un motivo pero deja vacío el campo de comentario y presiona confirmar,
  * **Entonces** el sistema interrumpe la transacción y muestra el mensaje bloqueante `"Debe ingresar un comentario"` (`MSG-MAS-ADM-004`).

### 6.4 Matriz de Trazabilidad a Historias de Usuario (INVEST)

| Subflujo / Capacidad Origen | Código de Historia | Título Oficial de la Historia | Bounded Context | Tipo de Historia | Entregable / Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Capacidad 1: Bandeja y Filtros con RBAC B2B** | `HU-MAS-021` | Bandeja de Consulta y Filtrado Multicriterio de Solicitudes de OC CAPEX con Gobernanza RBAC B2B | `atencion_orden_compra` | Consulta y Visualización | `04_borradores/HU-MAS-021/` (`Draft`) |
| **Capacidad 2: Detalle de Obra y POs** | `HU-MAS-022` | Auditoría e Inspección Modal de Detalle de Obra y Purchase Orders (POs) en OC CAPEX | `atencion_orden_compra` | Consulta / Auditoría Modal | `04_borradores/HU-MAS-022/` (`Draft`) |
| **Capacidad 3: Validación Edición Costo SAP** | `HU-MAS-023` | Conciliación y Validación Transaccional de Solicitudes de Edición de OC CAPEX con Costo SAP | `atencion_orden_compra` | Formulario / Mutación Atómica | `04_borradores/HU-MAS-023/` (`Draft`) |
| **Capacidad 4: Certificación Operativa Individual** | `HU-MAS-024` | Certificación Operativa Individual de Solicitudes de OC CAPEX con Asignación de Código Contable | `atencion_orden_compra` | Formulario / Mutación Atómica | `04_borradores/HU-MAS-024/` (`Draft`) |
| **Capacidad 5: Anulación de Posición OC** | `HU-MAS-025` | Validación y Confirmación de Anulación de Posición de Orden de Compra CAPEX | `atencion_orden_compra` | Formulario / Mutación Atómica | `04_borradores/HU-MAS-025/` (`Draft`) |
| **Capacidad 6: Desvío a Quiebre Capex** | `HU-MAS-026` | Suspensión Presupuestal y Desvío de Solicitudes de OC a Bandeja de Quiebres CAPEX | `atencion_orden_compra` | Dictamen / Transición de Estado | `04_borradores/HU-MAS-026/` (`Draft`) |
| **Capacidad 7: Visualización y Descarga Acta PDF** | `HU-MAS-027` | Generación, Visualización y Descarga de Acta de Certificación CAPEX en PDF con Firmas Digitales | `atencion_orden_compra` | Consulta y Descarga Documental | `04_borradores/HU-MAS-027/` (`Draft`) |
| **Capacidad 8: Evidencias Técnicas AWS S3** | `HU-MAS-028` | Exploración y Descarga de Evidencias Fotográficas y Técnicas de Obra en AWS S3 | `atencion_orden_compra` | Consulta y Descarga Documental | `04_borradores/HU-MAS-028/` (`Draft`) |

