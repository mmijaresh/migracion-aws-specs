---
flow_id: "FLUJO-MAS-ADM-OC-OPEX"
name: "Flujo Administrativo: Bandeja Orden Compra OPEX"
domain: "mas_despliegue"
subdomain: "administrativo"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-134"
  child_stories:
    - "HU-MAS-029"
    - "HU-MAS-030"
    - "HU-MAS-031"
    - "HU-MAS-032"
    - "HU-MAS-033"
    - "HU-MAS-034"
    - "HU-MAS-035"
    - "HU-MAS-036"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "mCreacionOCItemplan"
  permission_db_id: 283
  controller: "controllers/cf_itemplan/C_itemplan_creacion_oc.php"
  view: "views/vf_itemplan/v_itemplan_creacion_oc.php"
  module_js: "public/js/js_itemplan/jsItemplanCreacionOC.js"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-MAS-003"
  - "RN-MAS-006"
  - "RN-MAS-008"
  - "RN-MAS-024"
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-GLO-003"
---

# Flujo Administrativo: Bandeja Orden Compra OPEX (`/mCreacionOCItemplan`)

> **Identificador:** `FLUJO-MAS-ADM-OC-OPEX`  
> **Propósito Operativo:** Consola de supervisión, auditoría de imputación contable (CECO, Cuenta, Línea OPEX, Área Funcional), auditoría de partidas valorizadas de obra y actas de certificación, certificación operativa y gestión de quiebres presupuestales para solicitudes de Orden de Compra bajo gasto operativo (OPEX) en Más Despliegue.  
> **Ruta Legacy de Acceso:** `/mCreacionOCItemplan` (Permiso DB: `283` - Bandeja Orden Compra OPEX, Módulo Padre: `308` - Orden De Compra)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Administrativo / Certificación  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Gobernar de forma centralizada la supervisión analítica, la auditoría contable de combinatorias de gasto y la resolución transaccional de las solicitudes de Orden de Compra operativas (**OPEX**) en el dominio de Más Despliegue.

A diferencia del flujo de capital (CAPEX), el módulo OPEX opera directamente sobre la combinatoria contable de cuatro dimensiones (`Línea OPEX`, `CECO - Centro de Costos`, `Cuenta Contable` y `Área Funcional`), gestionando las órdenes registradas en `itemplan_solicitud_orden_compra` y permitiendo al Gestor de Despliegue y Administrador de OC:
1. **Consulta y Filtrado Multicriterio con Gobernanza RBAC B2B:** Segmentar solicitudes operativas por Estado, Promotor (con restricción estricta para cuentas corporativas B2B), Gerencia, Código de Solicitud y Código Itemplan.
2. **Auditoría de Detalle de Obra, Partidas de PO y Acta de Certificación:** Inspeccionar los datos maestros del Itemplan, el desglose de partidas valorizadas de mano de obra de transporte (`#tb_detalle_po`) y consultar el Acta de Certificación digital con el estado de sus firmas aprobatorias (`/getActaCertificacion`).
3. **Resolución Transaccional según Estado y Tipo de Solicitud:**
   - **CREACIÓN OC (`tipo_solicitud = 1`):** Redirección operativa a la consola de atención y asignación individual de OC/posición en SAP (`/reSolOcMantItemplan`).
   - **EDICIÓN OC (`tipo_solicitud = 2`):** Validación financiera e imputación del nuevo monto conciliado (`/valSolEdiOCopex`), actualizando el maestro de obra y habilitando certificaciones en espera.
   - **CERTIFICACIÓN OC (`tipo_solicitud = 3`):** Registro del Código Oficial de Certificación contable (`/certificarSolicitudOcOpex`), validando la presencia de las firmas digitales requeridas.
   - **ANULACIÓN POS. OC (`tipo_solicitud = 4`):** Confirmación y baja de posiciones de Orden de Compra (`/validarAnulacionOcOpex`), cancelando el compromiso presupuestal y actualizando la solicitud a atendida.
4. **Gestión de Quiebres Presupuestales OPEX:** Suspender solicitudes con insuficiencia de saldo en la línea OPEX configurada o con inconsistencias contables insubsanables, derivándolas con motivo formal a la **Bandeja de Quiebres Opex**.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Actividad Operativa / Fase | Gestor Integratel (TDP) | Administrador OC / Validador | Analista GETEC (Finanzas) | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Filtrado y Consulta en Bandeja con RBAC B2B** | **A / R** | **A / R** | I | **S** (Aplica Filtros RBAC) |
| **2. Auditoría de Detalle de Obra y Partidas de PO** | C | **A / R** | I | **R** (Renderiza Datasets) |
| **3. Consulta y Descarga de Acta de Certificación** | I | **A / R** | C | **S** (Entrega PDF Firmado) |
| **4. Validación de Edición de OC OPEX** | I | **A / R** | C | **R** (Valida y Persiste) |
| **5. Certificación de Solicitud con Código de Liquidación**| I | **A / R** | C | **R** (Actualiza Estado a Atendido) |
| **6. Validación de Anulación de Posición OC** | I | **A / R** | I | **R** (Registra Baja de Posición) |
| **7. Derivación y Suspensión a Quiebre OPEX** | **A / R** | **A / R** | I | **R** (Transita a Quiebre Opex) |
| **8. Descarga de Evidencias AWS S3 y Archivos de OC** | I | **A / R** | I | **S** (Entrega Archivos / ZIP) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Contextualización de Bandeja OPEX"]
        start_node(["🟢 Inicio: Acceso a /mCreacionOCItemplan"]) --> check_auth{"❓ ¿Sesión Activa y Permiso 283?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login / Bloqueo"]
        check_auth -- "Sí" --> load_console["📋 Desplegar Consola con Filtros de Cabecera"]
        load_console --> apply_filters["📝 Configurar Filtros: Estado, Promotor (RBAC), Gerencia, Solicitud, Itemplan"]
        apply_filters --> click_consultar["👆 Clic en 'CONSULTAR' (/filtrarTablaCOCItemPlan)"]
        click_consultar --> render_grid["📊 Desplegar Grilla Principal de Solicitudes OPEX"]
    end

    render_grid --> choose_action{"❓ ¿Acción Operativa sobre la Fila?"}

    subgraph S2 ["2. Operaciones de Auditoría y Consulta (Transversales)"]
        choose_action -- "Ver Detalle (Lupa)" --> open_detail_modal["🪟 Abrir Modal #modalCertificarHG (/getPtrByHGestionOCItemPlan)"]
        open_detail_modal --> inspect_detail["📋 Inspeccionar Datos de Obra y Partidas de PO (#tb_detalle_po)"]
        inspect_detail --> close_detail["Cerrar Modal"]

        choose_action -- "Ver Acta Certificación (PDF)" --> view_acta["📄 Abrir Acta de Certificación con Firmas (/getActaCertificacion)"]

        choose_action -- "Ver Evidencias (Carpeta)" --> open_aws_modal["🪟 Abrir Modal #modalEvidenciaAws (/tablaEvidenciaAws)"]
        open_aws_modal --> inspect_photos["📋 Inspeccionar Fotos y Documentos de Sustento en S3"]
        inspect_photos --> close_aws["Cerrar Modal"]

        choose_action -- "Descargar Archivo OC" --> download_oc["📥 Descargar PDF de OC Emitido"]
        choose_action -- "Descargar Cancelación" --> download_cancel["💼 Descargar Sustento de Cancelación"]
    end

    subgraph S3 ["3. Operaciones Transaccionales (Estado PENDIENTE)"]
        choose_action -- "Creación OC (Reloj)" --> nav_resol["🧭 Redirección a Consola de Asignación Individual (/reSolOcMantItemplan)"]

        choose_action -- "Edición OC (Check)" --> prompt_val_edicion["⚠️ Confirmar Validación de Edición (/valSolEdiOCopex)"]
        prompt_val_edicion --> save_edicion["💾 Actualizar Monto Devuelto y Transitar Solicitud a ATENDIDO"]

        choose_action -- "Certificación OC (Dinero)" --> open_cert_modal["🪟 Abrir Modal #modalCertifica"]
        open_cert_modal --> input_cod_cert["📝 Ingresar Código Oficial de Certificación"]
        input_cod_cert --> submit_cert["👆 Confirmar Certificación (/certificarSolicitudOcOpex)"]
        submit_cert --> save_cert["💾 Persistir Código y Transitar Solicitud a ATENDIDO"]

        choose_action -- "Anulación OC (Maletín)" --> confirm_anulacion["⚠️ Modal de Confirmación de Anulación"]
        confirm_anulacion --> submit_anula["👆 Confirmar Baja (/validarAnulacionOcOpex)"]
        submit_anula --> save_anula["💾 Registrar Anulación en BD y Transitar Solicitud a ATENDIDO"]

        choose_action -- "Desviar a Quiebre (X)" --> open_quiebre_modal["🪟 Abrir Modal #modaldQuiebre (/openModalQuiebreSolOcOpex)"]
        open_quiebre_modal --> input_quiebre["📝 Seleccionar Motivo y Redactar Comentario"]
        input_quiebre --> submit_quiebre["👆 Confirmar Quiebre (/enviarQuiebreSolOcOpex)"]
        submit_quiebre --> validate_quiebre{"❓ ¿Motivo y Comentario Completos?"}
        validate_quiebre -- "No" --> err_quiebre["⚠️ Excepción MSG-MAS-OPE-006 / MSG-MAS-OPE-007"]
        err_quiebre --> input_quiebre
        validate_quiebre -- "Sí" --> save_quiebre["💾 Transitar Obra a Quiebre Opex y Registrar Auditoría"]
    end

    save_edicion --> refresh_view["🔄 Actualizar Registro en Grilla"]
    save_cert --> refresh_view
    save_anula --> refresh_view
    save_quiebre --> refresh_view
    close_detail --> refresh_view
    view_acta --> refresh_view
    close_aws --> refresh_view

    refresh_view --> end_node(["🔴 Fin: Operación de Solicitud Concluida"])
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor / Administrador OC
    participant UI as Consola Web (/mCreacionOCItemplan)
    participant Core as Backend HubLean (C_itemplan_creacion_oc)
    participant Model as Modelo BD (m_itemplan_creacion_oc / m_utils)
    participant DB as Repositorio Base de Datos (MySQL / Aurora)
    participant S3 as Repositorio Amazon S3

    Note over Gestor,UI: 1. Consulta y Filtrado Multicriterio OPEX
    Gestor->>UI: 1. Accede a /mCreacionOCItemplan con sesión activa
    UI->>Core: 2. Validar permiso DB ID 283 y rol B2B
    Core->>Model: 3. Consultar catálogos (Gerencias, Promotores filtrados)
    Model-->>Core: 4. Retornar catálogos maestros
    Core-->>UI: 5. Renderizar vista v_itemplan_creacion_oc
    Gestor->>UI: 6. Selecciona filtros y pulsa "CONSULTAR"
    UI->>Core: 7. POST /filtrarTablaCOCItemPlan (estado, promotores, gerencia, solicitud, itemplan)
    Core->>Model: 8. m_itemplan_creacion_oc::getBandejaSolOC(filtros)
    Model->>DB: 9. SELECT sobre itemplan_solicitud_orden_compra, combinatoria_opex, lineaopex
    DB-->>Model: 10. Dataset con combinatoria contable (CECO, Cuenta, Línea, AF)
    Model-->>Core: 11. Retorna lista consolidada
    Core-->>UI: 12. Renderiza grilla principal de solicitudes OPEX

    alt Caso A: Auditoría y Consulta de Acta de Certificación Digital
        Gestor->>UI: 13a. Clic en Icono PDF de Acta (Solicitud Certificación)
        UI->>Core: 14a. GET /getActaCertificacion?codigo_solicitud=...
        Core->>Model: 15a. M_creacion_oc::getActaCertificacion(codigo_solicitud)
        Model->>DB: 16a. SELECT acta_certificacion, estados_firma, firmantes_acta
        DB-->>Model: 17a. Datos del acta y firmas digitales aprobadas (idEstadoFirma = 5)
        Core-->>UI: 18a. Retorna documento PDF firmado
        UI-->>Gestor: 19a. Despliega visor PDF en pestaña nueva del navegador

    else Caso B: Validación de Edición de OC OPEX
        Gestor->>UI: 13b. Clic en Icono Check de solicitud de Edición
        UI-->>Gestor: 14b. Diálogo de confirmación de validación de edición
        Gestor->>UI: 15b. Confirma validación
        UI->>Core: 16b. POST /valSolEdiOCopex (txtOC)
        Core->>Model: 17b. trans_begin() -> update_solicitud_ocV2() + update_itemplan()
        Model->>DB: 18b. UPDATE itemplan_solicitud_orden_compra (estado = 2) y planobra
        DB-->>Model: 19b. Transacción exitosa (commit)
        Core-->>UI: 20b. Retorna confirmación OK y actualiza fila
        UI-->>Gestor: 21b. Notifica actualización y transita a ATENDIDO

    else Caso C: Certificación de Solicitud de OC OPEX
        Gestor->>UI: 13c. Clic en Icono Dinero de solicitud de Certificación
        UI-->>Gestor: 14c. Despliega modal #modalCertifica
        Gestor->>UI: 15c. Ingresa Código Oficial de Certificación
        UI->>Core: 16c. POST /certificarSolicitudOcOpex (codigo_solicitud, codigo_certifica)
        Core->>Model: 17c. trans_begin() -> update_solicitud_oc_certi_opex()
        Model->>DB: 18c. UPDATE itemplan_solicitud_orden_compra (estado = 2, nro_certificacion)
        DB-->>Model: 19c. Transacción exitosa (commit)
        Core-->>UI: 20c. Retorna estado OK
        UI-->>Gestor: 21c. Notifica certificación exitosa y actualiza grilla

    else Caso D: Anulación de Posición OC
        Gestor->>UI: 13d. Clic en Icono Maletín Check (Anular Posición)
        UI-->>Gestor: 14d. Despliega modal de confirmación
        Gestor->>UI: 15d. Confirma anulación
        UI->>Core: 16d. POST /validarAnulacionOcOpex (cod_solicitud)
        Core->>Model: 17d. trans_begin() -> update_solicitud_oc_anulado()
        Model->>DB: 18d. UPDATE itemplan_solicitud_orden_compra (estado = 2) y planobra
        DB-->>Model: 19d. Transacción exitosa (commit)
        Core-->>UI: 20d. Retorna estado OK y notifica anulación de posición
        UI-->>Gestor: 21d. Actualiza registro en bandeja

    else Caso E: Derivación a Quiebre Presupuestal OPEX
        Gestor->>UI: 13e. Clic en Icono X (Suspender / Quiebre)
        UI->>Core: 14e. POST /openModalQuiebreSolOcOpex
        Core-->>UI: 15e. Retorna catálogo de motivos de quiebre
        UI-->>Gestor: 16e. Despliega modal #modaldQuiebre
        Gestor->>UI: 17e. Selecciona Motivo, redacta justificación y confirma
        UI->>Core: 18e. POST /enviarQuiebreSolOcOpex (codigoSolicitud, idMotivo, comentario, itemplan)
        Core->>Model: 19e. updatePlanObraQuiebre() + insertLogBandejaQuiebre()
        Model->>DB: 20e. UPDATE planobra (idMotivoQuiebre, comentarioQuiebre) e INSERT log_bandeja_quiebre
        DB-->>Model: 21e. Confirmación OK
        Core-->>UI: 22e. Notifica desvío exitoso a Bandeja Quiebres Opex
        UI-->>Gestor: 23e. Remueve solicitud de la vista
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
| **Botón CONSULTAR** | Botón `onclick` | Botón Acción | Texto: "CONSULTAR" | Invoca `filtrarTablaHG()`, ejecutando POST a `/filtrarTablaCOCItemPlan` y repintando `#contTabla`. |
| **Buscador Grilla** | DataTables Search | Input Texto | Filtrado en memoria client-side | Búsqueda instantánea sobre todas las columnas de la tabla. |

### 3.2 Grilla Principal de Solicitudes OPEX (`#contTabla` / `data-table`)
| Columna | Etiqueta UI | Tipo de Dato | Origen / Regla |
|---|---|---|---|
| **Acción** | `<th>` (Sin etiqueta) | Botones de Icono | Columna de botones de interacción según tupla `(estado, tipo_solicitud)`. |
| **Solicitud** | `SOLICITUD` | Alfanumérico | Código unívoco de la solicitud (`so.codigo_solicitud`). |
| **Fecha Creación** | `FECHA CREACION` | Fecha / Timestamp | Fecha de registro de la solicitud (`so.fecha_creacion`). |
| **Itemplan** | `ITEMPLAN` | Alfanumérico | Código identificador de la obra (`po.itemplan`). |
| **Transacción** | `TRANSACCION` | Texto | Tipología: `CREACION OC`, `EDICION OC`, `CERTIFICACION OC`, `ANULACION POS. OC`. |
| **Estado** | `ESTADO` | Texto | Condición de la solicitud: `PENDIENTE`, `ATENDIDO`, `CANCELADO`, `EN ESPERA DE EDICION`, `EN ESPERA DE ACTA`. |
| **Gerencia** | `GERENCIA` | Texto | Denominación de la gerencia responsable (`g.gerenciaDesc`). |
| **Promotor** | `PROMOTOR` | Texto | Nombre del promotor asignado (`pro.nom_promotor`). |
| **Proyecto** | `PROYECTO` | Texto | Nombre del proyecto macro (`p.proyectoDesc`). |
| **Subproyecto** | `SUBPROYECTO` | Texto | Nombre del subproyecto específico (`sp.subProyectoDesc`). |
| **EECC** | `EECC` | Texto | Empresa Colaboradora contratista (`e.empresaColabDesc`). |
| **Cesta** | `CESTA` | Alfanumérico | Código agrupador de compra generado en SAP. |
| **OC** | `OC` | Alfanumérico | Número de Orden de Compra oficial de SAP. |
| **Importe** | `IMPORTE` | Moneda | Monto total acumulado de mano de obra (`costo_total`). |
| **Línea OPEX** | `LINEA OPEX` | Texto | Denominación de la línea de presupuesto corriente (`linea_opex`). |
| **CECO** | `CECO` | Alfanumérico | Código de Centro de Costos contable asignado (`so.ceco`). |
| **Cuenta** | `CUENTA` | Alfanumérico | Código de Cuenta Contable para imputación financiera (`so.cuenta`). |
| **AF** | `AF` | Alfanumérico | Área Funcional contable de imputación (`so.area_funcional`). |
| **ID Producto** | `ID PRODUCTO` | Alfanumérico | Código de producto de telecomunicaciones (`so.id_producto`), derivado de la homologación contable en `cuenta_x_producto` según la cuenta OPEX asignada (o predeterminado según el tipo de contrato). |
| **Nro. Cert.** | `#CERT` | Alfanumérico | Número correlativo oficial de certificación emitido. |
| **Gestor** | `GESTOR` | Texto | Nombre del gestor de red responsable. |
| **Usua Valida** | `USUA VALIDA` | Texto | Nombre del usuario que resolvió la transacción. |
| **Fecha Valida** | `FECHA VALIDA` | Timestamp | Marca temporal de la resolución. |

### 3.3 Modales Transaccionales y Paneles de Auditoría
| Componente Modal | Identificador DOM | Elementos y Campos Internos | Comportamiento y Validación |
| **Modal Detalle de Solicitud** | `#modalCertificarHG` | • Tab `DETALLE OBRA` (`#data-table2`)<br>• Tab `DETALLE PO` (`#tb_detalle_po`) | Invoca `/getPtrByHGestionOCItemPlan`. Desglosa en pestaña 1 los datos maestros de obra/PO y en pestaña 2 las partidas de transporte (`m_utils::getDetallePoTransp`): códigos, partidas, baremos, costos, cantidades inicial/final y totales. |
| **Visor Acta de Certificación** | `<a>` target="_blank" | • Enlace con parámetro `codigo_solicitud`<br>• Documento PDF generado | Invoca `/getActaCertificacion`. Habilitado para solicitudes de Certificación (`tipo_solicitud = 3`). Permite verificar la existencia y aprobación de las firmas digitales requeridas (`RN-MAS-008`). |
| **Modal de Evidencias AWS** | `#modalEvidenciaAws` | • Grilla de archivos fotográficos y técnicos<br>• Enlaces autenticados de descarga | Invoca `/tablaEvidenciaAws`. Permite auditar sustentos fotográficos en Amazon S3. |
| **Modal Certificación OC** | `#modalCertifica` | • Input `#codCertificacion`<br>• Botón `#btnSaveCert` | Exige código alfanumérico no vacío. Invoca POST a `/certificarSolicitudOcOpex`. |
| **Modal Derivación Quiebre** | `#modaldQuiebre` | • Select `#contCmbMotivo`<br>• Textarea `#txtComentario`<br>• Botón de confirmación | Invoca `/openModalQuiebreSolOcOpex` para cargar motivos. Exige selección de motivo y justificación obligatoria. Invoca `/enviarQuiebreSolOcOpex`. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Expiración de sesión de usuario autenticado | `MSG-MAS-OPE-001` | `Su sesion a terminado, Refresque la pantalla y vuelva a iniciar Sesion. / Su sesion ha expirado ingrese nuevamente.` | SEGURIDAD / RBAC | Redirección inmediata a pantalla de autenticación | "Su sesión ha terminado. Refresque la pantalla y vuelva a iniciar sesión." |
| Identificador de Hoja de Gestión no válido al consultar detalle | `MSG-MAS-OPE-002` | `ERROR Hoja Gestion No valido.` | SOPORTE HUBLEAN | Cierre de petición y advertencia | "Hoja de Gestión o Solicitud no válida." |
| Estado de hoja no admisible para certificar | `MSG-MAS-OPE-003` | `Estado de Hoja No Valida.` | ADMINISTRADOR OC | Bloqueo de transacción de certificación | "Estado de Hoja No Válido para la operación solicitada." |
| Intento de certificar hoja de gestión sin POs asociadas | `MSG-MAS-OPE-004` | `La Hoja de Gestion debe tener almenos 1 PO para Certificarla.` | ADMINISTRADOR OC | Bloqueo de certificación contable | "La Hoja de Gestión debe tener al menos 1 PO para Certificarla." |
| Error al validar código de desmontaje en certificación | `MSG-MAS-OPE-005` | `error al enviar el codigo de desmontaje, verificar.` | OPERACIONES / DESMONTAJE | Interrupción de transacción de certificación | "Error al enviar el código de desmontaje, verificar." |
| Intento de derivar a quiebre sin redactar justificación | `MSG-MAS-OPE-006` | `Debe ingresar un comentario` | GESTOR INTEGRATEL | Bloqueo de modal `#modaldQuiebre` | "Debe ingresar un comentario" |
| Intento de derivar a quiebre sin seleccionar motivo de catálogo | `MSG-MAS-OPE-007` | `Debe seleccionar un motivo` | GESTOR INTEGRATEL | Bloqueo de modal `#modaldQuiebre` | "Debe seleccionar un motivo" |
| Intento de rechazo en proyectos con política de no-rechazo activa | `MSG-MAS-OPE-008` | `HUBLEAN NO PERMITE RECHAZAR, COORDINAR CON EL ADMINISTRADOR DEL SISTEMA.` | ADMINISTRADOR HUBLEAN | Bloqueo de acción y notificación directiva | "HUBLEAN NO PERMITE RECHAZAR, COORDINAR CON EL ADMINISTRADOR DEL SISTEMA." |
| Insuficiencia presupuestal en línea OPEX configurada | `MSG-MAS-OPE-009` | `alertaSinPresupuestoCerti()` | GETEC / PRESUPUESTO | Notificación preventiva y bloqueo de certificación | "La solicitud no cuenta con saldo presupuestal suficiente en la línea OPEX configurada." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-024` (Consistencia Contable de la Combinatoria OPEX):** Toda solicitud de compra OPEX debe contar obligatoriamente con una correlación válida y activa entre las cuatro dimensiones financieras: `Línea OPEX`, `CECO (Centro de Costos)`, `Cuenta Contable` y `Área Funcional`. Solicitudes con combinatorias inactivas o no homologadas son bloqueadas antes de emitirse hacia SAP.
* **`RN-MAS-003` (Identificador Único y Trazabilidad de Solicitud de OC):** Toda solicitud de orden de compra debe contar con código correlativo único anual (`YYYY-MM-XXXXX`) y relacionar estrictamente un único Itemplan base.
* **`RN-MAS-006` (Disparo Condicional de Solicitud de Edición de OC):** Si el monto final liquidado difiere del importe cotizado original de la OC, se genera una solicitud de Edición de OC en estado `PENDIENTE`. La validación de esta edición actualiza el maestro de obra y habilita la solicitud de certificación vinculada que se encontraba en espera (`estado = 4`).
* **`RN-MAS-008` (Sincronización de Edición y Firmas para Habilitar Certificación):** Una solicitud de tipo Certificación OC (`tipo_solicitud = 3`) solo puede ser procesada y certificada si el 100% de los firmantes configurados en el subproyecto han emitido su firma digital aprobatoria en el Acta de Certificación (`idEstadoFirma = 5`).
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda resolución de edición, certificación, anulación o desvío a quiebre debe persistir de forma atómica el identificador de usuario (`usuario_valida`), marca de tiempo (`fecha_valida`) y los valores transaccionales anteriores y nuevos.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** Dos administradores no pueden procesar concurrentemente la misma solicitud de OC; la primera transacción aprobada bloquea y finaliza el registro para las consultas subsecuentes.
* **`RN-GLO-003` (Gobernanza de Acceso RBAC para Promotores B2B):**
  - Usuarios con privilegio `VIEW_ONLY_B2B` solo tienen autorización para consultar y operar solicitudes vinculadas al promotor B2B.
  - Usuarios con privilegio `VIEW_ALL_DATA_EXCEPT_B2B` tienen expresamente bloqueado el acceso a obras y solicitudes del promotor B2B.

---

## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Filtrado Multicriterio con Imputación Contable OPEX
* **Propósito Operativo:** Permitir al Gestor o Administrador de OC segmentar y consultar el universo de solicitudes de compra OPEX aplicando filtros combinados y visualizando la combinatoria contable asignada (CECO, Cuenta, Línea OPEX, AF).
* **Criterios de Entrada (Filtros):** `selectEstado`, `selectPromotores` (array), `selectGerencia`, `txtSolicitud`, `txtItemplan`.
* **Lógica de Decisión y Reglas de Negocio:** Evaluar los privilegios de sesión del usuario (`VIEW_ONLY_B2B` vs `VIEW_ALL_DATA_EXCEPT_B2B`). Construir la consulta SQL dinámica sobre `itemplan_solicitud_orden_compra` enlazada con `combinatoria_opex`, `lineaopex`, `planobra` y `promotor`. Retornar el dataset ordenado descendentemente por código de solicitud.
* **Resultado y Efecto de Negocio:** Renderizado dinámico de la grilla principal con las columnas de imputación contable y control de compras.
* 📌 *Traza Legacy de Verificación:* Endpoint `/filtrarTablaCOCItemPlan` -> `C_itemplan_creacion_oc::filtrarTabaCOC()`.

#### Capacidad 2: Auditoría Integral de Detalle de Obra y Partidas de Mano de Obra (POs)
* **Propósito Operativo:** Desplegar en un modal interactivo de dos pestañas la información estructural de la obra y el listado analítico de partidas de mano de obra valorizadas de las POs vinculadas (Transporte / Mantenimiento).
* **Criterios de Entrada:** `codigo_solicitud` (`hg`), `tipo_solicitud` (`ts`), `id_hoja_gestion` (`idhg`).
* **Lógica de Decisión y Reglas de Negocio:** Consultar `m_creacion_oc::getPtrsByHojaGestion()` para datos de cabecera de la obra, zonal, subproyecto y contrato (`#data-table2`). Ejecutar `m_utils::getDetallePoTransp()` para recuperar la matriz de partidas valorizadas (`#tb_detalle_po`): código de partida, descripción, baremo normado, precio pactado, cantidad inicial, cantidad final y total valorizado.
* **Resultado y Efecto de Negocio:** Despliegue del modal `#modalCertificarHG` permitiendo corroborar la conformidad técnica y física antes de certificar o editar.
* 📌 *Traza Legacy de Verificación:* Endpoint `/getPtrByHGestionOCItemPlan` -> `C_itemplan_creacion_oc::getPtrsByHojaGestion()`.

#### Capacidad 3: Consulta y Descarga de Acta de Certificación Digital con Firmas
* **Propósito Operativo:** Permitir al auditor de OC y analista de certificación consultar e inspeccionar el documento oficial del Acta de Certificación y el estado de cumplimiento de las firmas digitales aprobatorias del expediente.
* **Criterios de Entrada:** `codigo_solicitud`.
* **Lógica de Decisión y Reglas de Negocio:** Habilitado para solicitudes en estado `PENDIENTE` (`1`, `4`, `5`) con tipología de Certificación (`tipo_solicitud = 3`). Recuperar el expediente y generar la vista del documento oficial en PDF conteniendo el detalle de firmantes, roles y marcas de tiempo de aprobación (`RN-MAS-008`).
* **Resultado y Efecto de Negocio:** Despliegue en pestaña independiente del Acta de Certificación formal, acreditando la conformidad legal y técnica previa al ingreso del código de liquidación contable.
* 📌 *Traza Legacy de Verificación:* Endpoint `/getActaCertificacion` -> `C_creacion_oc::getActaCertificacion()`.

#### Capacidad 4: Validación Transaccional de Edición de OC OPEX y Conciliación Financiera
* **Propósito Operativo:** Validar la solicitud de Edición de OC OPEX confirmando el monto devuelto o modificado, actualizando el maestro de obra y liberando solicitudes de certificación pendientes.
* **Criterios de Entrada:** `txtOC` (código de solicitud).
* **Lógica de Decisión y Reglas de Negocio:** Validar sesión activa (`MSG-MAS-OPE-001`). Iniciar transacción atómica (`trans_begin`): actualizar `itemplan_solicitud_orden_compra` a estado `ATENDIDO` (`2`), actualizar `planobra`, y si existía solicitud de certificación en espera (`estado = 4`), habilitarla automáticamente a estado `PENDIENTE` (`1`) (`RN-MAS-008`).
* **Resultado y Efecto de Negocio:** Regularización financiera del expediente de compra OPEX y habilitación del circuito de certificación.
* 📌 *Traza Legacy de Verificación:* Endpoint `/valSolEdiOCopex` -> `C_itemplan_creacion_oc::validarSolicitudEdicionOC()`.

#### Capacidad 5: Certificación Operativa de Solicitud OPEX con Código de Liquidación
* **Propósito Operativo:** Formalizar la certificación contable de la solicitud de OC OPEX mediante la imputación del Código Oficial de Certificación.
* **Criterios de Entrada:** `codigo_solicitud`, `codigo_certifica`.
* **Lógica de Decisión y Reglas de Negocio:** Validar que la solicitud se encuentre en estado `PENDIENTE` y que las firmas digitales del acta se encuentren completas (`idEstadoFirma = 5`). Iniciar transacción: actualizar `itemplan_solicitud_orden_compra` a `ATENDIDO` (`2`), registrar `nro_certificacion` y usuario validador. En obras con bolsa presupuestal, actualizar la tabla `planobra_bolsa`.
* **Resultado y Efecto de Negocio:** Cierre contable de la orden de compra OPEX y pase a la fase de pago a la empresa colaboradora.
* 📌 *Traza Legacy de Verificación:* Endpoint `/certificarSolicitudOcOpex` -> `C_itemplan_creacion_oc::certificarSolicitudOc()`.

#### Capacidad 6: Validación de Anulación de Posición OC OPEX
* **Propósito Operativo:** Procesar la anulación de posiciones de compra solicitadas para una obra OPEX, cancelando el compromiso presupuestal y registrando la baja de la posición asociada.
* **Criterios de Entrada:** `cod_solicitud`.
* **Lógica de Decisión y Reglas de Negocio:** Validar sesión activa (`MSG-MAS-OPE-001`). Iniciar transacción atómica (`trans_begin`): actualizar `itemplan_solicitud_orden_compra` a estado `ATENDIDO` (`2`) con marca de anulación procesada y registrar la cancelación de la posición en el plan de obra (`update_solicitud_oc_anulado`).
* **Resultado y Efecto de Negocio:** Posición de OC anulada formalmente en el sistema, liberación de compromisos presupuestales y actualización de la solicitud a atendida.
* 📌 *Traza Legacy de Verificación:* Endpoint `/validarAnulacionOcOpex` -> `C_itemplan_creacion_oc::validarAnulacionOcOpex()`.

#### Capacidad 7: Suspensión Presupuestal y Desvío a Bandeja de Quiebres Opex
* **Propósito Operativo:** Suspender una solicitud de OC OPEX que presenta inconsistencias en la combinatoria contable o falta de saldo en la línea OPEX, derivándola a la célula de Quiebres Opex.
* **Criterios de Entrada:** `codigoSolicitud`, `idMotivo`, `comentario`, `itemplan`.
* **Lógica de Decisión y Reglas de Negocio:** Validar selección obligatoria de motivo (`MSG-MAS-OPE-007`) y comentario (`MSG-MAS-OPE-006`). Verificar si el proyecto admite rechazo (`MSG-MAS-OPE-008`). Actualizar `planobra` asignando `idMotivoQuiebre`, `comentarioQuiebre`, `usuario_rechazo` y `fecha_rechazo`. Insertar registro en `log_bandeja_quiebre`.
* **Resultado y Efecto de Negocio:** Obra suspendida y enrutada a la Bandeja de Quiebres Opex para reasignación de bolsas por Finanzas.
* 📌 *Traza Legacy de Verificación:* Endpoints `/openModalQuiebreSolOcOpex` y `/enviarQuiebreSolOcOpex` -> `C_itemplan_creacion_oc::enviarQuiebreSolOcOpex()`.

#### Capacidad 8: Inspección de Evidencias Técnicas AWS S3 y Descarga de Documentos
* **Propósito Operativo:** Permitir al auditor de OC revisar las fotografías y documentos probatorios de ejecución de obra cargados en la nube.
* **Criterios de Entrada:** `itemplan`.
* **Lógica de Decisión y Reglas de Negocio:** Consultar `siom_obra_evidencias` y recuperar las rutas prefijadas en Amazon S3. Renderizar el listado en `#modalEvidenciaAws` con enlaces directos autenticados.
* **Resultado y Efecto de Negocio:** Confirmación visual de la existencia técnica de los trabajos liquidados bajo gasto corriente.
* 📌 *Traza Legacy de Verificación:* Endpoint `/tablaEvidenciaAws` -> `C_itemplan_creacion_oc::tablaEvidenciaAws()`.

### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las resoluciones transaccionales ejecutadas en esta bandeja alimentan a los siguientes procesos:
1. **Consola de Asignación Individual de OC (`/reSolOcMantItemplan`):** Para solicitudes de Creación de OC (`tipo_solicitud = 1`), la bandeja redirige a la interfaz individual donde se gestiona la asignación de Cesta, Número de OC y Posición para el Itemplan (propagando por parámetro `sol`, `codigo_u` y `codigo_d`).
2. **Bandeja de Quiebres Opex (`getBandejaQuiebreOpex`):** Las solicitudes suspendidas mediante la Capacidad 7 transicionan de inmediato a esta bandeja especializada, donde la célula de presupuesto corriente gestiona la ampliación o traspaso de líneas OPEX.
3. **ERP SAP (Módulo Contable / Control de Gestión):** La combinatoria contable validada (CECO, Cuenta Contable y Área Funcional) garantiza la imputación directa de las Hojas de Entrada de Servicio (HES) y facturas en el centro de costos correcto de la gerencia operativa.
4. **Circuito de Pagos a Empresas Colaboradoras:** El registro del Código de Certificación (Capacidad 5) y la disponibilidad del expediente habilitan a la contrata para facturar los servicios corrientes.

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST / BDD)

* **Escenario 1: Consulta de Solicitudes OPEX con Visualización de Combinatoria Contable (Happy Path):**
  * **Dado que** el usuario cuenta con permiso RBAC `283` y accede a `/mCreacionOCItemplan`,
  * **Cuando** selecciona el estado `PENDIENTE` y pulsa "CONSULTAR",
  * **Entonces** el sistema despliega la grilla de solicitudes mostrando las columnas de Línea OPEX, CECO, Cuenta Contable y Área Funcional correspondientes a cada obra.

* **Escenario 2: Consulta de Acta de Certificación Digital con Firmas Aprobadas:**
  * **Dado que** una solicitud de Certificación OPEX (`tipo_solicitud = 3`) se encuentra en estado `PENDIENTE` en la grilla,
  * **Cuando** el usuario hace clic sobre el icono PDF del registro,
  * **Entonces** el sistema abre en una pestaña nueva el Acta de Certificación oficial generada por `/getActaCertificacion`, permitiendo auditar la totalidad de las firmas digitales de los responsables del subproyecto antes de ingresar el código de certificación.

* **Escenario 3: Certificación Conforme de Solicitud OPEX:**
  * **Dado que** una solicitud de Certificación OPEX (`tipo_solicitud = 3`) se encuentra en estado `PENDIENTE` y cuenta con sus firmas digitales aprobadas (`idEstadoFirma = 5`),
  * **Cuando** el usuario ingresa el código `"CERT-OPEX-2026-0012"` en `#modalCertifica` y presiona "Aceptar",
  * **Entonces** el sistema actualiza la solicitud a estado `ATENDIDO`, persiste el código de certificación con marca de auditoría y refresca la fila en la grilla.

* **Escenario 4: Anulación de Posición OC:**
  * **Dado que** una solicitud de Anulación de Posición (`tipo_solicitud = 4`) es confirmada por el usuario,
  * **Cuando** el backend ejecuta `validarAnulacionOcOpex()`,
  * **Entonces** el sistema actualiza la solicitud a `ATENDIDO`, cancela la posición de compra en el plan de obra y refresca el registro en la grilla.

* **Escenario 5: Derivación Exitosa a Bandeja de Quiebres Opex:**
  * **Dado que** una obra carece de saldo presupuestal en su línea OPEX asignada,
  * **When** el gestor hace clic en el icono de quiebre (X), selecciona el motivo `"SIN SALDO LINEA OPEX"` (`idMotivo = 86`), redacta el comentario justificativo y presiona confirmar,
  * **Entonces** el sistema actualiza la obra a estado de quiebre, inserta la auditoría en `log_bandeja_quiebre` y notifica el desvío exitoso a la Bandeja de Quiebres Opex.

### 6.4 Matriz de Trazabilidad a Historias de Usuario (INVEST)

| Subflujo / Capacidad Origen | Código de Historia | Título Oficial de la Historia | Bounded Context | Tipo de Historia | Entregable / Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Capacidad 1: Bandeja y Filtros con Imputación Contable** | `HU-MAS-029` | Bandeja de Consulta y Filtrado Multicriterio de Solicitudes de OC OPEX con Imputación Contable y Gobernanza B2B | `atencion_orden_compra` | Consulta y Visualización | `04_borradores/HU-MAS-029/` (`Draft`) |
| **Capacidad 2: Detalle de Obra y Partidas de PO** | `HU-MAS-030` | Auditoría e Inspección Modal de Detalle de Obra y Partidas de Mano de Obra (POs) en OC OPEX | `atencion_orden_compra` | Consulta / Auditoría Modal | `04_borradores/HU-MAS-030/` (`Draft`) |
| **Capacidad 3: Acta de Certificación en PDF** | `HU-MAS-031` | Generación, Consulta y Descarga de Acta de Certificación OPEX en PDF con Firmas Digitales | `atencion_orden_compra` | Consulta y Descarga Documental | `04_borradores/HU-MAS-031/` (`Draft`) |
| **Capacidad 4: Validación de Edición de OC OPEX** | `HU-MAS-032` | Validación Transaccional de Solicitudes de Edición de OC OPEX y Conciliación Financiera | `atencion_orden_compra` | Formulario / Mutación Atómica | `04_borradores/HU-MAS-032/` (`Draft`) |
| **Capacidad 5: Certificación Individual OPEX** | `HU-MAS-033` | Certificación Operativa Individual de Solicitudes de OC OPEX con Asignación de Código Contable | `atencion_orden_compra` | Formulario / Mutación Atómica | `04_borradores/HU-MAS-033/` (`Draft`) |
| **Capacidad 6: Anulación de Posición OC OPEX** | `HU-MAS-034` | Validación y Confirmación de Anulación de Posición de Orden de Compra OPEX | `atencion_orden_compra` | Formulario / Mutación Atómica | `04_borradores/HU-MAS-034/` (`Draft`) |
| **Capacidad 7: Desvío a Quiebres Opex** | `HU-MAS-035` | Suspensión Presupuestal y Desvío de Solicitudes de OC a Bandeja de Quiebres OPEX | `atencion_orden_compra` | Dictamen / Transición de Estado | `04_borradores/HU-MAS-035/` (`Draft`) |
| **Capacidad 8: Evidencias Técnicas AWS S3** | `HU-MAS-036` | Inspección y Descarga de Evidencias Fotográficas y Técnicas de Obra OPEX en AWS S3 | `atencion_orden_compra` | Consulta y Descarga Documental | `04_borradores/HU-MAS-036/` (`Draft`) |

