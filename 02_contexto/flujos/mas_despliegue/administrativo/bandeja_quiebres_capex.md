---
flow_id: "FLUJO-MAS-ADM-QUIEBRE-CAPEX"
name: "Flujo Administrativo: Bandeja de Regularización Presupuestal y Quiebres OC CAPEX"
domain: "mas_despliegue"
subdomain: "administrativo"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-134"
  child_stories:
    - "HU-MAS-037"
    - "HU-MAS-038"
    - "HU-MAS-039"
    - "HU-MAS-040"
    - "HU-MAS-041"
    - "HU-MAS-042"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "getBandejaPresuOCCapex"
  permission_db_id: 329
  controller: "controllers/cf_certificacion/C_bandeja_presupuesto_oc_capex.php"
  view: "views/vf_certificacion/v_bandeja_presupuesto_oc_capex.php"
  module_js:
    - "public/jquery.numeric/jquery.numeric-min.js"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-MAS-008"
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-MAS-024"
  - "RN-MAS-028"
  - "RN-MAS-029"
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-GLO-006"
---

# Flujo Administrativo: Bandeja de Regularización Presupuestal y Quiebres OC CAPEX (`/getBandejaPresuOCCapex`)

> **Identificador:** `FLUJO-MAS-ADM-QUIEBRE-CAPEX`  
> **Propósito Operativo:** Consola central de gestión financiera y resolución de contingencias presupuestales para solicitudes de Orden de Compra (OC) y obras financiadas con fondos de capital (CAPEX) detenidas por quiebre de fondos (insuficiencia en PEP 1 / PEP 2, discrepancias o falta de partidas). Permite a GETEC auditar déficits, reasignar elementos PEP, regularizar evidencias documentales o dictaminar la liberación de fondos (contando además en la bandeja con la opción de rollback/devolución de obra, la cual está restringida en código a 2 usuarios específicos y no habilitada para GETEC).  
> **Ruta Legacy de Acceso:** `/getBandejaPresuOCCapex` (Permiso DB: `329` - Bandeja Regularización Presupuesto OC CAPEX, Módulo Padre: `308` - Orden De Compra)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Administrativo / Certificación  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Gobernar la inspección, tratamiento y dictamen resolutivo de todas las solicitudes de Orden de Compra (Creación, Edición y Certificación) bajo modalidad de financiamiento de capital (**CAPEX**) que han sido derivadas a estado de excepción o **quiebre presupuestal** debido a:
1. **Insuficiencia de Saldo en Elemento PEP 1 / PEP 2:** Fondos asignados en SAP inferiores al costo total o monto requerido de la solicitud (`requerido > monto_disponible_sap`).
2. **Quiebre Documental de Certificación (Motivos 103 y 114):** Solicitudes en espera de acta o certificación pendientes de sustento fotográfico o regularización de evidencias técnicas.
3. **Quiebre por Exceso Porcentual de Edición:** Incrementos presupuestarios en adendas que superan el umbral de tolerancia paramétrica del contrato.

El módulo provee al equipo de **GETEC (Gestión Económica / Finanzas)** las capacidades operativas para:
* **Consultar y Filtrar:** Visualizar las solicitudes en quiebre mediante filtros por Gerencia, Promotor (con segregación de clientes B2B) y Responsable.
* **Liberación con Reasignación de PEP 1:** Reemplazar el elemento PEP deficitario por una nueva PEP 1 activa con saldo disponible y forzar el sub-elemento PEP 2 correlativo base (`PEP1-001`).
* **Liberación Estándar de Fondos:** Habilitar la solicitud manteniendo su estructura contable original tras una ampliación de fondos registrada en SAP.
* **Regularización de Evidencias:** Cargar archivos contenedores comprimidos (`.zip`) con el informe fotográfico y técnico de pruebas para subsanar quiebres documentales.
* **Rollback / Devolución de Obra (Restricción Operativa en Legacy):** Si bien la opción se encuentra presente en la bandeja de quiebres, **el equipo de GETEC no puede hacer uso de esta funcionalidad**, ya que en el sistema legacy está habilitada exclusivamente para dos (2) usuarios específicos configurados directamente en el código fuente. Su función técnica en el sistema consiste en cancelar las solicitudes de certificación/edición en quiebre, registrar el motivo justificativo y devolver el Itemplan al estado operativo `PRE-LIQUIDADO` (`idEstadoPlan = 9`) para corrección de partidas por la contrata.
* **Cancelación de Solicitud:** Desestimar de forma atómica la solicitud en quiebre y limpiar la bandera presupuestal de la obra.

#### Consideraciones de Modernización Arquitectónica y Seguridad:
* **Desacoplamiento de Rutas RPA Legacy:** Las rutas históricas nombradas como bots (`/liberarSolicitudRobotRPA`, `/getBandejaSolPdtPptRobot`) se consolidan en la arquitectura Target (Genesis / Spring Boot 3) bajo servicios REST estándar (`/api/v1/mas-despliegue/capex/quiebres/...`).
* **Sustitución de Listas Hardcoded por RBAC Dinámico:** Se erradican los arrays e identificadores de usuario embebidos en código (tanto `Cobra::usuariosLiberarQuiebreAdm` como los dos usuarios hardcoded que autorizan la devolución de obra), reemplazándolos por scopes JWT granulares (`SCOPE_ADMIN_FINANCIERO_QUIEBRES`, `SCOPE_ROLLBACK_OBRA_QUIEBRES`, `SCOPE_REGULARIZAR_EVIDENCIA`).

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Actividad Operativa / Fase | Analista GETEC (Finanzas) | Gestor Integratel (TDP) | EECC (Contrata) | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Monitoreo y Filtrado de Solicitudes en Quiebre** | **A / R** | I | - | **S** (Valida Permiso DB 329) |
| **2. Evaluación de Déficit y Saldo Disponible SAP** | **A / R** | C | - | **R** (Calcula Gap Presupuestal) |
| **3. Dictamen de Liberación (con o sin cambio de PEP)** | **A / R** | I | - | **R** (Actualiza PEP y Transita Solicitud) |
| **4. Carga y Regularización de Evidencias Técnicas** | **A / R** | C | I | **R** (Sube a S3 y Persiste Trama) |
| **5. Devolución / Rollback de Obra a Pre-Liquidado** | **-** *(Opción visible en bandeja pero inhabilitada para GETEC)* | C | I | **R** *(Restringido en código legacy a 2 usuarios autorizados)* |
| **6. Cancelación Formal de Solicitud en Quiebre** | **A / R** | I | - | **R** (Marca Cancelado y Desvincula) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Consulta Multicriterio"]
        start_node(["🟢 Inicio: Acceso a /getBandejaPresuOCCapex"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> check_permiso{"❓ ¿Cuenta con Permiso DB ID 329?"}
        check_permiso -- "No" --> redirect_denied["🔴 Bloquear Acceso / Redirigir"]
        check_permiso -- "Sí" --> check_b2b{"❓ ¿Filtro B2B Activo en Perfil?"}
        check_b2b -- "Solo B2B" --> lock_b2b["🔒 Fijar Promotor B2B Único"]
        check_b2b -- "Excluir B2B" --> exclude_b2b["🔓 Excluir Promotor B2B de Combos"]
        check_b2b -- "Estándar" --> load_filters["📋 Cargar Combos Gerencia, Promotor, Responsable"]
        lock_b2b --> load_filters
        exclude_b2b --> load_filters
        load_filters --> apply_filters["🔍 Aplicar Filtros y Clic en 'Mostrar Bandeja'"]
        apply_filters --> render_table["📊 Renderizar Grilla con Solicitudes en Quiebre"]
    end

    subgraph S2 ["2. Evaluación y Selección de Acción Resolutiva"]
        render_table --> select_action{"❓ ¿Acción Operativa Seleccionada?"}
        select_action -- "Liberar Solicitud" --> open_modal_lib["📋 Abrir Modal Liberar Solicitud (#modalLiberarSol)"]
        select_action -- "Regularizar Evidencia" --> open_modal_evi["📋 Abrir Modal Regularizar Evidencia (#modalReguEvidencia)"]
        select_action -- "Devolver Obra" --> prompt_devolucion["💬 Abrir Confirmación con Comentario de Rechazo"]
        select_action -- "Cancelar Solicitud" --> confirm_cancel["⚠️ Confirmar Cancelación de Solicitud"]
        select_action -- "Liberación Administrativa" --> confirm_lib_adm["⚡ Ejecutar Liberación Administrativa Directa"]
    end

    subgraph S3 ["3. Procesamiento Transaccional de Dictamen"]
        open_modal_lib --> choose_pep_opt{"❓ ¿Modalidad de Liberación?"}
        choose_pep_opt -- "Cambiar PEP (Opción S)" --> input_pep["📝 Ingresar Nueva PEP 1 (Máscara P-XXXX-XX...)"]
        input_pep --> validate_pep{"❓ ¿PEP 1 Válida?"}
        validate_pep -- "No" --> alert_pep["⚠️ Alerta: Ingrese una PEP 1 válida"]
        validate_pep -- "Sí" --> exec_lib_pep["⚙️ Ejecutar /liberarSolicitudRobotRPA (Acción: S)"]
        choose_pep_opt -- "Solo Liberar (Opción P)" --> exec_lib_std["⚙️ Ejecutar /liberarSolicitudRobotRPA (Acción: P)"]

        open_modal_evi --> upload_zip["📁 Adjuntar Archivo .zip/.rar de Evidencia"]
        upload_zip --> validate_zip{"❓ ¿Archivo .zip Válido?"}
        validate_zip -- "No" --> alert_zip["⚠️ Alerta: Solo archivos .zip autorizados"]
        validate_zip -- "Sí" --> exec_regu_evi["⚙️ Ejecutar /reguEviQuiebrePinMasDespliegue"]

        prompt_devolucion --> check_comment{"❓ ¿Ingresó Comentario?"}
        check_comment -- "No" --> alert_comment["⚠️ Alerta: Debe ingresar comentario"]
        check_comment -- "Sí" --> exec_devolver["⚙️ Ejecutar /devolverObraQuiebreCapex"]

        confirm_cancel --> exec_cancel["⚙️ Ejecutar /cancelarSolicitudQuiebre"]
        confirm_lib_adm --> exec_lib_adm["⚙️ Ejecutar /liberarQuiebreAdm"]
    end

    exec_lib_pep --> refresh_grid["🔄 Actualizar Grilla y Notificar Éxito"]
    exec_lib_std --> refresh_grid
    exec_regu_evi --> refresh_grid
    exec_devolver --> refresh_grid
    exec_cancel --> refresh_grid
    exec_lib_adm --> refresh_grid

    refresh_grid --> end_node(["🔴 Fin: Dictamen Aplicado y Trazabilidad Registrada"])
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor GETEC as Analista GETEC (Finanzas)
    participant UI as Consola Bandeja Quiebres (/getBandejaPresuOCCapex)
    participant Core as Backend HubLean (C_bandeja_presupuesto_oc_capex)
    participant ModelCapex as Modelo m_bandeja_presupuesto_oc_capex
    participant ModelUtils as Modelo m_utils
    participant S3 as Storage de Objetos (AWS S3)
    participant DB as Aurora PostgreSQL (DB)

    Note over GETEC,UI: Fase 1: Consulta y Filtrado de Solicitudes
    GETEC->>UI: 1. Ingresa a la Bandeja de Quiebres CAPEX
    UI->>Core: 2. Petición GET /getBandejaPresuOCCapex
    Core->>Core: 3. Valida sesión activa y evalúa permiso DB ID 329
    Core->>ModelCapex: 4. getBandejaSolPdtPresupuesto(filtros)
    ModelCapex->>DB: 5. Consulta obras con flg_presupuesto_oc IN (1,2) y estado en quiebre
    DB-->>ModelCapex: 6. Retorna registros con costo, saldo SAP, PEP1, PEP2 y motivo
    ModelCapex-->>Core: 7. Retorna lista de solicitudes
    Core-->>UI: 8. Renderiza vista con filtros de cabecera y grilla de datos

    Note over GETEC,UI: Fase 2: Dictamen de Liberación con Cambio de PEP
    GETEC->>UI: 9. Clic en icono "Liberar Solicitud" (openModalLiberarSol)
    UI-->>GETEC: 10. Despliega modal #modalLiberarSol con opciones CAMBIAR PEP / LIBERAR
    GETEC->>UI: 11. Selecciona "CAMBIAR PEP", ingresa nueva PEP 1 y pulsa "Aceptar"
    UI->>Core: 12. Petición POST /liberarSolicitudRobotRPA (itemplan, codigoSolicitud, newPep1, accion='S')
    Core->>DB: 13. Inicia transacción trans_begin()
    Core->>ModelCapex: 14. updateSolicitudesPdt(itemplan, newPep1, newPep1-001)
    opt Si la obra registra solicitudes de edición (countSolEdicionByItemplan > 0)
        Core->>ModelUtils: 15. actualizarSolicitudCertiPdt(itemplan, idUsuario) -> estado = 1 PENDIENTE (RN-MAS-008)
    end
    Core->>ModelUtils: 16. insertLogBandejaQuiebre(tipo_log='LIBERADO', modulo_log='MAS DESPLIEGUE')
    Core->>ModelCapex: 17. updatePlanobra(flg_presupuesto_oc=null, usuario_liberacion)
    Core->>ModelCapex: 18. insertarLogSeguimientoSolOcRpa('LIBERAR Y CAMBIAR PEP')
    Core->>DB: 19. Confirma transacción trans_commit()
    Core-->>UI: 20. Retorna error=0 y grilla actualizada
    UI-->>GETEC: 21. Muestra notificación de liberación exitosa

    Note over GETEC,UI: Fase 3: Devolución / Rollback de Obra (Restricción: visible en grilla pero restringida a 2 usuarios en código - No GETEC)
    opt Devolución de Obra a Pre-Liquidado (Solo usuarios autorizados en código legacy)
        GETEC->>UI: 22. Clic en icono "Rollback de Obra" (devolverObra - ejecutado solo por usuario autorizado)
        UI-->>GETEC: 23. Despliega prompt exigiendo comentario justificativo
        GETEC->>UI: 24. Ingresa comentario y confirma
        UI->>Core: 25. Petición POST /devolverObraQuiebreCapex (codigoSolicitud, itemplan, comentario)
        Core->>DB: 26. Inicia transacción trans_begin()
        Core->>ModelUtils: 27. actualizarSolicitudCapex(estado=3, 'CANCELADO DESDE QUIEBRE')
        opt Cancelación concurrente de solicitud vinculada
            Core->>ModelUtils: 28. actualizarSolicitudCapex(solicitudHermana, estado=3, 'CANCELADO DESDE QUIEBRE')
        end
        Core->>ModelUtils: 29. insertLogDevolucionObra(comentario, origen=1)
        Core->>ModelCapex: 30. updatePlanobra(idEstadoPlan=9, flg_presupuesto_oc=null, descripcion='ROLL BACK...')
        Core->>DB: 31. Confirma transacción trans_commit()
        Core-->>UI: 32. Notifica devolución conforme y recarga bandeja
    end
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Filtros y Controles de Cabecera
| Control UI | Selector DOM / Name | Tipo Funcional | Valores Admisibles / Origen | Comportamiento y Validación |
|---|---|---|---|---|
| **Filtro Gerencia** | `#cmbGerencia` | Select2 Múltiple | Catálogo de Gerencias activas | Filtra obras vinculadas a la gerencia técnica responsable del proyecto. |
| **Filtro Promotor** | `#cmbPromotor` | Select2 Múltiple | Catálogo de Promotores comerciales | Condicionado por privilegios del usuario: si posee `VIEW_ONLY_B2B` se bloquea fijando el promotor B2B; si posee `VIEW_ALL_DATA_EXCEPT_B2B` excluye B2B. |
| **Filtro Responsable** | `#cmbResponsable` | Select2 Múltiple | Catálogo de Gestores de Obra | Filtra por el usuario responsable asignado al Itemplan. |
| **Botón Mostrar Bandeja** | `#btnBuscar` | Botón Acción | Texto: "Mostrar Bandeja" | Ejecuta la función `filtrarTabla()`, disparando el endpoint POST `/getBandejaSolPdtPptRobot` y refrescando la grilla sin recargar la página. |
| **Botón Liberación Masiva** | `#btnLiberar` | Botón Acción | Texto: "Liberación Masiva" | Ejecuta `goToLiberacionMasiva(1)`, abriendo en una nueva pestaña la consola `/LiberacionMasivaQuiebre/get?origen=1`. |

### 3.2 Grilla de Resultados (`#data-table`)
La grilla de resultados expone 25 columnas oficiales de análisis financiero y operativo:

| # | Columna | Origen / Campo BD | Descripción Funcional de Negocio |
|---|---|---|---|
| 1 | **ACCIÓN** | Dinámico (Iconos) | Botones de acción contextual según estado y rol: (1) **Liberar Solicitud** (`flg_presupuesto_oc == 1` o posterior a regularizar evidencia), (2) **Regularizar Evidencia** (quiebres 103/114 en solicitudes de certificación), (3) **Rollback de Obra** (obras en `EN CERTIFICACIÓN` con solicitudes 2 o 3, reservado a perfiles autorizados), (4) **Descargar Acta PDF** (`getActaCertificacion` para solicitudes 2 o 3), (5) **Liberación Administrativa Directa** (atribución especial GETEC), y (6) **Cancelar Solicitud** (suprimido en UI legacy `#20240424-000003`, expuesto vía API RBAC). |
| 2 | **GESTOR** | `usuario.nombres` | Nombre del gestor de despliegue que registró la obra. |
| 3 | **RESPONSABLE** | `tb_reporte_situacion_obra.responsable_quiebre` | Responsable asignado para la atención del quiebre. |
| 4 | **GERENCIA** | `gerencia.gerenciaDesc` | Gerencia a la que pertenece el proyecto. |
| 5 | **PROMOTOR** | `promotor.nom_promotor` | Promotor comercial asociado al subproyecto. |
| 6 | **FECHA QUIEBRE** | `planobra.fecha_rechazo` | Fecha y hora exacta en la que se registró la contingencia. |
| 7 | **ITEMPLAN** | `planobra.itemplan` | Código identificador unívoco de la obra (13 caracteres). |
| 8 | **PROYECTO** | `proyecto.proyectoDesc` | Macrocátalogo de proyecto de inversión. |
| 9 | **SUBPROYECTO** | `subproyecto.subProyectoDesc` | Tipología específica de la obra. |
| 10 | **EE.CC.** | `empresacolab.empresaColabDesc` | Empresa colaboradora contratista adjudicada. |
| 11 | **SOLICITUD** | `solicitud_orden_compra.codigo_solicitud` | Código de solicitud de compra (`YYYY-MM-XXXXX`). |
| 12 | **TRANSACCION** | `tipo_pc` | Tipo de operación: `CREACION OC`, `EDICION OC`, `CERTIFICACION OC` o `ANULA POS OC`. |
| 13 | **ESTADO SOLICITUD** | `solicitud_orden_compra_estado.descripcion` | Estado de la solicitud (`PENDIENTE`, `ATENDIDO`, `EN ESPERA DE ACTA`). |
| 14 | **MOTIVO** | `motivo.motivoDesc` | Motivo oficial del quiebre (ej. Falta de Presupuesto PEP 1, Regularización Evidencia). |
| 15 | **COMENTARIO** | `planobra.comentarioQuiebre` | Justificación técnica registrada al momento del rechazo. |
| 16 | **S/. COSTO TOTAL** | `ixs.costo_unitario_mo` | Costo total cotizado o liquidado de la mano de obra. |
| 17 | **S/. ULTIMO COSTO** | `utoc.costo_unitario_mo` | Último costo formal registrado en la OC previa. |
| 18 | **S/. COSTO REQUE.** | `costo - ultimo_costo_oc` | Diferencia económica neta requerida para la adenda o certificación. |
| 19 | **S/. MONTO DISPO. SAP** | `sap_detalle.monto_temporal` | Saldo presupuestal disponible reportado por SAP ERP (resaltado en verde). |
| 20 | **PEP 1** | `solicitud_orden_compra.pep1` | Código de proyecto de inversión nivel 1 en SAP. |
| 21 | **PEP 2** | `solicitud_orden_compra.pep2` | Grafo presupuestal específico nivel 2. |
| 22 | **CESTA** | `solicitud_orden_compra.cesta` | Identificador de cesta de compras SAP. |
| 23 | **ORDEN DE COMPRA** | `solicitud_orden_compra.orden_compra` | Número oficial de OC generado en SAP MM. |
| 24 | **USUARIO QUIEBRE** | `nom_quiebre` | Usuario que derivó la obra a quiebre. |
| 25 | **FECHA A QUIEBRE** | `planobra.fecha_rechazo` | Timestamp de marca de auditoría. |

### 3.3 Catálogo de Modales y Formularios de Acción

#### Modal 1: Liberar Solicitud (`#modalLiberarSol`)
* **Propósito:** Permitir al analista autorizar la liberación presupuestal de la orden de compra, seleccionando si se mantiene la estructura contable existente o si se imputa una nueva PEP 1.
* **Controles Internos:**
  * **Selector de Modalidad (`radioOpcion`):**
    * Opción `S` (CAMBIAR PEP): Despliega el contenedor `#contInputPEP1S`.
    * Opción `P` (LIBERAR): Oculta el contenedor de entrada de PEP y limpia el campo.
  * **Campo Nueva PEP 1 (`#inputP1S`):** Input tipo texto con máscara de entrada obligatoria `data-mask="P-0000-00-0000-00000"`.
* **Botón de Acción:** Botón "Aceptar", invoca la función `liberarSolicitud()`.

#### Modal 2: Regularizar Evidencia (`#modalReguEvidencia`)
* **Propósito:** Cargar el sustento técnico y fotográfico de obras detenidas por motivos de evidencia (quiebres 103 y 114 en solicitudes de certificación).
* **Controles Internos:**
  * **Input Archivo (`#fileTable`):** Componente de carga de archivos que restringe la extensión exclusivamente a paquetes comprimidos `.zip` o `.rar`.
* **Botón de Acción:** Botón "Guardar", invoca `regularizarEvidencia()`.

#### Modal 3: Devolución / Rollback de Obra (Prompt SweetAlert)
* **Propósito:** Confirmar la cancelación de solicitudes en quiebre y devolver la obra al estado previo de pre-liquidación.
* **Controles Internos:**
  * **Área de Texto Comentario (`#comentarioText`):** Campo `textarea` obligatorio, con longitud máxima de 512 caracteres, para asentar la justificación formal del rollback.
* **Botón de Acción:** Confirmación "SI", invoca `devolverObraQuiebreCapex`.

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Expiración de sesión de usuario autenticado | `MSG-MAS-QBR-001` | `$idUsuario == null` / `redirect('login')` | SEGURIDAD / RBAC | Redirección inmediata a login | "Su sesión ha expirado, por favor vuelva a logearse." |
| Usuario sin permiso DB ID 329 asignado | `MSG-MAS-QBR-002` | `$result['hasPermiso'] == false` | SEGURIDAD / RBAC | Bloqueo de acceso a la bandeja | "Acceso denegado: no cuenta con privilegios para la Bandeja de Quiebres CAPEX." |
| Intento de liberar sin seleccionar modalidad | `MSG-MAS-QBR-003` | `optionRadioGlobal == null` | ANALISTA GETEC | Bloqueo preventivo en modal | "Debe seleccionar una acción para guardar." |
| Campo PEP 1 vacío al seleccionar opción 'CAMBIAR PEP' | `MSG-MAS-QBR-004` | `newPep1 == null \|\| newPep1 == ""` | ANALISTA GETEC | Bloqueo preventivo en modal | "Debe ingresar una pep1 para guardar." |
| Formato de archivo de evidencia no permitido | `MSG-MAS-QBR-005` | `!in_array($tipoArchivo, $arrayTipos)` | ANALISTA GETEC | Rechazo inmediato de carga | "Solo puede cargar archivos de tipo .zip!!" |
| Carga de evidencia vacía (sin archivo seleccionado) | `MSG-MAS-QBR-006` | `count($_FILES) == 0` | ANALISTA GETEC | Bloqueo preventivo en modal | "Debe seleccionar un archivo para procesar data!!" |
| Omisión de comentario en devolución de obra | `MSG-MAS-QBR-007` | `comentario == null \|\| comentario == ""` | ANALISTA GETEC | Bloqueo de confirmación en prompt | "Debe Ingresar un comentario!" |
| Inconsistencia o ausencia de código de solicitud/Itemplan | `MSG-MAS-QBR-008` | `codigoSolicitud == null \|\| itemplan == null` | SOPORTE HUBLEAN | Interrupción de transacción | "No se encontró el código de solicitud o Itemplan." |
| Intento de liberación administrativa sin rol autorizado | `MSG-MAS-QBR-009` | `!in_array($idUsuario, $usuariosLinkLiberar)` | SEGURIDAD / RBAC | Ocultamiento del botón en grilla | "Acción no autorizada: requiere privilegios de supervisión financiera." |
| Falla al transferir archivo de evidencias hacia S3 | `MSG-MAS-QBR-010` | `count($resp) == 0` en envío AWS | INFRAESTRUCTURA | Rollback transaccional de BD | "No se guardó la evidencia, verificar." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-008` (Sincronización Obligatoria entre Edición de OC y Firmas para Certificar):** Cuando se dictamina la liberación de una solicitud de edición de OC que se encontraba en quiebre, el sistema evalúa concurrentemente la existencia de solicitudes de edición asociadas al Itemplan (`countSolEdicionByItemplan > 0`) y, de ser así, ejecuta el desbloqueo y promoción de la solicitud de certificación acoplada hacia el estado `PENDIENTE` (`estado = 1`), permitiendo la continuidad del circuito de certificación.
* **`RN-MAS-010` (Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX):** Esta bandeja gobierna estrictamente órdenes de compra financiadas mediante inversiones de capital (**CAPEX**), auditando y reasignando elementos `PEP 1` y `PEP 2` y excluyendo cualquier tratamiento de cuentas operativas o CECOs.
* **`RN-MAS-022` (Validación de Disponibilidad Presupuestal PEP 1):** El quiebre presupuestal se suscita cuando el costo requerido supera el saldo temporal disponible en SAP (`sap_detalle.monto_temporal`). La liberación con cambio de PEP exige verificar que la nueva PEP 1 cuente con balance positivo antes de derivarla nuevamente al motor de atención de compras.
* **`RN-MAS-024` (Unicidad de Orden de Compra y Ausencia de Quiebres Presupuestales):** Ninguna solicitud en quiebre puede ser atendida ni transitar a `EN OBRA` o `CERTIFICADO` mientras mantenga activa la bandera de quiebre (`flg_presupuesto_oc IN (1,2)`). La resolución formal del quiebre limpia dicha bandera de forma atómica.
* **`RN-MAS-028` (Bifurcación de Solicitudes y Derivación a Bandeja de Quiebres):** Las solicitudes de edición o certificación derivadas a quiebre durante la validación de obra quedan pausadas hasta que GETEC dictamine su liberación o su devolución a pre-liquidación.
* **`RN-MAS-029` (Control de Quiebre por Exceso de Porcentaje en Edición):** Las solicitudes que hayan quebrado por rebasar los umbrales de tolerancia porcentual entre el costo final y la cotización inicial requieren una justificación administrativa obligatoria asentada en el log de quiebres.
* **`RN-GLO-001` (Secuencia Obligatoria de Estados del Itemplan):** El rollback de obra retrotrae el ciclo de vida del Itemplan desde su estado actual de excepción o `EN CERTIFICACIÓN` (`idEstadoPlan = 22`) al estado formal **`PRE-LIQUIDADO`** (`idEstadoPlan = 9`), permitiendo a la contrata subsanar partidas sin quebrar la trazabilidad cronológica.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo RBAC/JWT):** Toda consulta y transacción de mutación en la bandeja exige la validación previa del token JWT y la verificación de permisos en el catálogo unificado de autorizaciones.
* **`RN-GLO-006` (Estándar de Archivos y Límites de Carga):** Los archivos comprimidos de regularización de evidencias deben cumplir estrictamente con los formatos permitidos (`.zip`, `.rar`) y no exceder el tamaño máximo individual de **10 MB**.

---

## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Filtrado Multicriterio de Solicitudes en Quiebre
* **Propósito Operativo:** Permitir al equipo de GETEC listar, segmentar y auditar en tiempo real todas las solicitudes de OC CAPEX detenidas por insuficiencia de fondos o quiebre documental.
* **Criterios de Entrada:** Filtros opcionales por Gerencia (`cmbGerencia`), Promotor (`cmbPromotor`) y Responsable (`cmbResponsable`), condicionados por las restricciones de visibilidad de clientes B2B.
* **Lógica de Decisión y Reglas de Negocio:** Consultar las solicitudes con `flg_presupuesto_oc IN (1,2)` vinculadas a órdenes de compra activas. Calcular el déficit económico neto:
  $$\text{Costo Requerido} = \text{Costo MO} - \text{Último Costo OC}$$
  Cruzar contra `sap_detalle` para exhibir el saldo disponible en SAP y clasificar el motivo de quiebre (`motivo.motivoDesc`).
* **Resultado y Efecto de Negocio:** Despliegue de la tabla interactiva `#data-table` con las 25 columnas de detalle y botones de acción habilitados según el perfil.
* 📌 *Traza Legacy de Verificación:* Endpoint `/getBandejaSolPdtPptRobot` -> `C_bandeja_presupuesto_oc_capex::filtrarTabla()`.

#### Capacidad 2: Dictamen de Liberación Presupuestal y Reasignación de PEP 1
* **Propósito Operativo:** Autorizar la reactivación de una solicitud en quiebre, permitiendo opcionalmente reemplazar la PEP 1 agotada por una nueva estructura PEP con fondos suficientes.
* **Criterios de Entrada:** Identificador del Itemplan, código de solicitud, indicador de acción (`S` para cambio de PEP, `P` para mantener PEP) y valor alfanumérico de la nueva PEP 1.
* **Lógica de Decisión y Reglas de Negocio:**
  * Si la acción es `S`: Validar formato de la nueva PEP 1 (`MSG-MAS-QBR-004`), actualizar la solicitud con `pep1 = newPep1` y derivar el grafo hijo correlativo `pep2 = newPep1-001`.
  * Limpiar la marca de quiebre presupuestal de la obra, registrando el usuario y fecha-hora de la liberación.
  * Registrar la trazabilidad y auditoría de la liberación (asentando el usuario responsable, timestamp, la modalidad aplicada —'LIBERAR Y CAMBIAR PEP' o 'SOLO LIBERAR'— y la nueva estructura PEP imputada) en la bitácora histórica de seguimiento de solicitudes y quiebres.
  * **Sincronización Acoplada (`RN-MAS-008`):** Si la obra registra solicitudes de edición concurrentes (`countSolEdicionByItemplan > 0`), el sistema invoca `actualizarSolicitudCertiPdt` para promover la solicitud de certificación vinculada hacia estado `PENDIENTE` (`estado = 1`), desbloqueando la continuidad del flujo.
* **Resultado y Efecto de Negocio:** La solicitud queda formalmente habilitada y se enruta de inmediato hacia la consola de atención masiva de compras (`/upMasiOcMen`).
* 📌 *Traza Legacy de Verificación:* Endpoint `/liberarSolicitudRobotRPA` -> `C_bandeja_presupuesto_oc_capex::liberarSolicitudRobotRPA()`.

#### Capacidad 3: Regularización de Evidencia Documental y Fotográfica
* **Propósito Operativo:** Subsanar los quiebres documentales (motivos 103 y 114) en solicitudes de certificación mediante la carga obligatoria del expediente fotográfico de pruebas.
* **Criterios de Entrada:** Archivo comprimido adjunto en formato `.zip` o `.rar`, Itemplan y código de solicitud.
* **Lógica de Decisión y Reglas de Negocio:** Validar el formato/MIME-type del archivo (`MSG-MAS-QBR-005`), transferir el objeto digital hacia el repositorio seguro de almacenamiento cloud bajo la ruta estandarizada de evidencias de obra, registrar las URLs del expediente y marcar la obra con la condición de evidencia regularizada.
* **Resultado y Efecto de Negocio:** Subsanación documental del quiebre, habilitando la solicitud para su posterior liberación y certificación contable.
* 📌 *Traza Legacy de Verificación:* Endpoint `/reguEviQuiebrePinMasDespliegue` -> `C_bandeja_presupuesto_oc_capex::regularizarEvidenciaQuiebre()`.

#### Capacidad 4: Devolución y Rollback de Obra a Estado Pre-Liquidado
* **Propósito Operativo:** Revertir una obra cuyo quiebre no puede ser resuelto económicamente, cancelando las solicitudes vinculadas y devolviéndola a la bandeja de validación de Integratel para ajuste de partidas por la contrata.
* **Restricción Operativa Legacy:** Aunque la opción y el icono de devolución se muestran en la grilla de la Bandeja de Quiebres, **el equipo de GETEC no puede hacer uso de esta funcionalidad**. En el sistema legacy se encuentra habilitada de manera exclusiva para dos (2) usuarios configurados directamente en el código fuente. En la arquitectura Target, esta operación se gestionará mediante el scope de seguridad granular `SCOPE_ROLLBACK_OBRA_QUIEBRES`.
* **Criterios de Entrada:** Código de solicitud, Itemplan y comentario obligatorio de rechazo (máximo 512 caracteres) ejecutado por un usuario con privilegio explícito.
* **Lógica de Decisión y Reglas de Negocio:** Validar comentario no vacío (`MSG-MAS-QBR-007`). En una transacción atómica:
  * Cancelar la solicitud activa marcando estado `CANCELADO` (`estado = 3`), usuario responsable, timestamp de cancelación y motivo `"CANCELADO DESDE QUIEBRE"`.
  * Cancelar concurrentemente la solicitud hermana acoplada (si se devuelve una solicitud de certificación de tipo 3, cancela la solicitud de edición vinculada de tipo 2 vía `getInfoEdicion`; si se devuelve una edición de tipo 2, cancela la certificación vinculada de tipo 3 vía `getInfoCertificacion`).
  * Asentar la justificación en la bitácora histórica de devoluciones de obra.
  * Transicionar el ciclo de vida del Itemplan desde su estado actual de contingencia (`EN CERTIFICACIÓN` - `idEstadoPlan = 22`) hacia **`PRE-LIQUIDADO`** (`idEstadoPlan = 9`), limpiando la marca de quiebre presupuestal y asentando en la descripción: `"ROLL BACK DESDE BANDEJA DE QUIEBRES CAPEX : " . $comentario`.
* **Resultado y Efecto de Negocio:** La obra retorna a la cola de validación técnica de Integratel (`/bandejaValida`), permitiendo a la EECC re-liquidar partidas y corregir los montos excesivos.
* 📌 *Traza Legacy de Verificación:* Endpoint `/devolverObraQuiebreCapex` -> `C_bandeja_presupuesto_oc_capex::devolverObraQuiebreCapex()`.

#### Capacidad 5: Cancelación Unitaria de Solicitud en Quiebre
* **Propósito Operativo:** Desestimar y anular una solicitud de OC que ha quedado obsoleta o improcedente dentro del circuito de quiebres.
* **Criterios de Entrada:** Código de solicitud e Itemplan.
* **Lógica de Decisión y Reglas de Negocio:** Registrar el evento en la bitácora de auditoría de quiebres con tipo `'LIBERADO POR CANCELAR SOLICITUD'`, limpiar la condición de quiebre de la obra y transitar la solicitud a estado `CANCELADO` (`estado = 3`).
* **Nota Operativa de Evolución:** En el sistema legacy, el botón de acción en la grilla fue suprimido mediante ticket `#20240424-000003` para evitar cancelaciones descontroladas por usuarios operativos; no obstante, la capacidad a nivel de backend y servicio REST permanece como facultad administrativa controlada bajo scope de seguridad RBAC.
* **Resultado y Efecto de Negocio:** Baja formal de la solicitud sin afectar el estado macro de la obra.
* 📌 *Traza Legacy de Verificación:* Endpoint `/cancelarSolicitudQuiebre` -> `C_bandeja_presupuesto_oc_capex::cancelarSolicitudQuiebre()`.

#### Capacidad 6: Liberación Administrativa Directa de Contingencia
* **Propósito Operativo:** Proveer un mecanismo acelerado de liberación para usuarios de supervisión financiera con atribución especial, evitando el ingreso manual de formularios modales.
* **Criterios de Entrada:** Código de solicitud e Itemplan.
* **Lógica de Decisión y Reglas de Negocio:** Validar pertenencia a los roles/scopes autorizados en el catálogo de seguridad. Ejecutar la habilitación directa de la solicitud de quiebre y asentar la traza con comentario `"ADMINISTRATIVO"`.
* **Resultado y Efecto de Negocio:** Liberación inmediata de la solicitud de quiebre.
* 📌 *Traza Legacy de Verificación:* Endpoint `/liberarQuiebreAdm` -> `C_bandeja_presupuesto_oc_capex::liberarQuiebreAdm()`.

### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
Esta consola es la compuerta de desahogo y regularización previa para dos grandes procesos del ciclo de vida de Más Despliegue:
1. **Consola de Atención Masiva de Compras (`/upMasiOcMen`):** Las solicitudes liberadas pierden la marca de quiebre y quedan inmediatamente disponibles para ser importadas en los lotes de atención de Cestas y OCs emitidas por SAP.
2. **Bandeja de Validación y Liquidación de Obra (`/bandejaValida`):** Las obras devueltas mediante rollback retornan al estado `PRE-LIQUIDADO`, permitiendo al Gestor Integratel y a la Contrata acordar el reajuste de partidas y generar una nueva solicitud con montos acordes al presupuesto disponible.

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST / BDD)

* **Escenario 1: Liberación Exitosa de Solicitud con Reasignación de PEP 1 (Happy Path):**
  * **Dado que** una solicitud de creación de OC se encuentra en la bandeja de quiebres por falta de fondos en PEP 1,
  * **Cuando** el analista de GETEC abre el modal de liberación, selecciona la opción "CAMBIAR PEP", ingresa una nueva PEP 1 válida con saldo y pulsa "Aceptar",
  * **Entonces** el sistema actualiza la PEP 1 y PEP 2 de la solicitud, limpia la bandera `flg_presupuesto_oc`, registra la auditoría en `log_bandeja_quiebre` y remueve la fila de la grilla de quiebres pendientes.

* **Escenario 2: Bloqueo de Liberación por PEP 1 Inválida o Vacía:**
  * **Dado que** el analista ha seleccionado la opción "CAMBIAR PEP" en el modal de liberación,
  * **Cuando** intenta guardar dejando el campo de texto vacío o con una máscara incompleta,
  * **Entonces** el sistema bloquea el envío transaccional y muestra la alerta `"Debe ingresar una pep1 para guardar."` (`MSG-MAS-QBR-004`).

* **Escenario 3: Rollback Exitoso de Obra hacia Estado Pre-Liquidado:**
  * **Dado que** una solicitud de certificación de obra se encuentra en quiebre presupuestal no subsanable en estado `EN CERTIFICACIÓN` (`idEstadoPlan = 22`), y es gestionada por un usuario con permiso explícito (restringido en legacy a 2 usuarios en código; en Target mediante `SCOPE_ROLLBACK_OBRA_QUIEBRES`),
  * **Cuando** el usuario autorizado pulsa la acción "Rollback de Obra", ingresa una justificación técnica detallada y confirma la operación,
  * **Entonces** el sistema cancela la solicitud de compra (y su solicitud hermana acoplada de edición/certificación si existiese), transiciona el Itemplan al estado **`PRE-LIQUIDADO`** (`idEstadoPlan = 9`), registra el log en `tb_log_devoluciones_obra` y recarga la bandeja.

* **Escenario 4: Bloqueo de Rollback por Omisión de Comentario Justificativo:**
  * **Dado que** el usuario autorizado hace clic en la acción de devolución de obra,
  * **Cuando** confirma el diálogo sin escribir ningún texto en el campo de comentario,
  * **Entonces** el sistema detiene el avance y despliega la advertencia `"Debe Ingresar un comentario!"` (`MSG-MAS-QBR-007`).

* **Escenario 5: Regularización Exitosa de Evidencias en S3:**
  * **Dado que** una obra registra quiebre documental por falta de expediente (motivo 114),
  * **Cuando** el usuario adjunta un archivo en formato `.zip` y confirma la subida,
  * **Entonces** el sistema transfiere el archivo al bucket seguro S3, registra las rutas en `siom_obra_evidencias`, actualiza `flg_regu_evi_quiebre = 1` y muestra la confirmación de regularización exitosa.

### 6.4 Matriz de Trazabilidad a Historias de Usuario (INVEST)

| Subflujo / Capacidad Origen | Código de Historia | Título Oficial de la Historia | Bounded Context | Tipo de Historia | Entregable / Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Capacidad 1: Consulta y Filtrado Multicriterio** | `HU-MAS-037` | Bandeja de Consulta y Filtrado Multicriterio de Solicitudes en Quiebre CAPEX con Segmentación B2B y Análisis de Déficit SAP | `atencion_orden_compra` | Consulta y Visualización | `04_borradores/HU-MAS-037/` (`Draft`) |
| **Capacidad 2: Dictamen de Liberación Presupuestal** | `HU-MAS-038` | Dictamen de Liberación Presupuestal y Reasignación de PEP 1 en Solicitudes de OC CAPEX | `atencion_orden_compra` | Formulario / Mutación Atómica | `04_borradores/HU-MAS-038/` (`Draft`) |
| **Capacidad 3: Regularización de Evidencias** | `HU-MAS-039` | Regularización y Carga de Evidencias Técnicas/Fotográficas en S3 para Solicitudes en Quiebre CAPEX | `atencion_orden_compra` | Formulario / Carga de Archivos | `04_borradores/HU-MAS-039/` (`Draft`) |
| **Capacidad 4: Devolución y Rollback de Obra** | `HU-MAS-040` | Devolución y Rollback Transaccional de Obra CAPEX a Estado Pre-Liquidado | `atencion_orden_compra` | Dictamen / Transición de Estado | `04_borradores/HU-MAS-040/` (`Draft`) |
| **Capacidad 5: Cancelación Unitaria de Solicitud** | `HU-MAS-041` | Cancelación Atómica y Desvinculación de Solicitud de OC en Quiebre CAPEX | `atencion_orden_compra` | Mutación / Cancelación Atómica | `04_borradores/HU-MAS-041/` (`Draft`) |
| **Capacidad 6: Liberación Administrativa Directa** | `HU-MAS-042` | Liberación Administrativa Directa de Contingencia Presupuestal CAPEX | `atencion_orden_compra` | Mutación / Atribución Especial | `04_borradores/HU-MAS-042/` (`Draft`) |

