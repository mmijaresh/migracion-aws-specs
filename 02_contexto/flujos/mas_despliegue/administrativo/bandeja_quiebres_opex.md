---
flow_id: "FLUJO-MAS-ADM-QUIEBRE-OPEX"
name: "Flujo Administrativo: Bandeja de Regularización Presupuestal y Quiebres OC OPEX"
domain: "mas_despliegue"
subdomain: "administrativo"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-134"
  child_stories:
    - "HU-MAS-043"
    - "HU-MAS-044"
    - "HU-MAS-045"
    - "HU-MAS-046"
    - "HU-MAS-047"
    - "HU-MAS-048"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "getBandejaQuiebreOpex"
  permission_db_id: 337
  controller: "controllers/cf_certificacion/C_bandeja_presupuesto_oc_opex.php"
  view: "views/vf_certificacion/v_bandeja_presupuesto_oc_opex.php"
  module_js: []
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-MAS-003"
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-MAS-024"
  - "RN-MAS-028"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo Administrativo: Bandeja de Regularización Presupuestal y Quiebres OC OPEX (`/getBandejaQuiebreOpex`)

> **Identificador:** `FLUJO-MAS-ADM-QUIEBRE-OPEX`  
> **Propósito Operativo:** Consola central de control financiero y resolución de contingencias presupuestales para solicitudes de Orden de Compra (OC) y obras financiadas bajo la modalidad de gasto operativo (OPEX) detenidas por quiebre de fondos (insuficiencia en la Línea OPEX, inconsistencias en CECO, Cuenta Contable o Área Funcional). Permite a GETEC auditar saldos proyectados, reasignar combinatorias contables autorizadas o dictaminar la liberación de fondos para atención en SAP (contando además en la bandeja con la opción de rollback/devolución de obra, la cual está restringida en código a 2 usuarios específicos y no habilitada para GETEC).  
> **Ruta Legacy de Acceso:** `/getBandejaQuiebreOpex` (Permiso DB: `337` - Bandeja de Quiebres Opex, Módulo Padre: `308` - Orden De Compra)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Administrativo / Certificación  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Gobernar la inspección, tratamiento y dictamen resolutivo de todas las solicitudes de Orden de Compra (Creación, Edición y Certificación) bajo modalidad de gasto operativo (**OPEX**) que han sido derivadas a estado de excepción o **quiebre presupuestal** debido a:
1. **Insuficiencia de Saldo en Línea OPEX de la Fase Activa:** Presupuesto proyectado insuficiente en la bolsa asignada a la combinación de Subproyecto, Fase, Línea OPEX y Proveedor (`disponible_proyectado < costo_requerido`).
2. **Inconsistencias en Combinatoria Contable:** Desalineación entre el Centro de Costos (CECO), la Cuenta Contable y el Área Funcional (AF) respecto a los catálogos autorizados del subproyecto.
3. **Quiebre por Discrepancia en Edición o Certificación:** Diferencias entre el costo final liquidado y la orden previa sin cobertura en la cuenta operativa asignada.

El módulo provee al equipo de **GETEC (Gestión Económica / Finanzas)** las capacidades operativas para:
* **Consultar y Filtrar:** Listar las solicitudes en quiebre mediante filtros por Gerencia, Promotor (con segregación de clientes B2B) y Responsable.
* **Liberación con Reasignación de Combinatoria Contable:** Reemplazar el CECO, Cuenta Contable, Área Funcional y Línea OPEX deficitarios por una combinatoria activa que cuente con saldo presupuestal proyectado suficiente.
* **Liberación Estándar sin Cambio de Cuenta:** Habilitar la solicitud manteniendo su estructura contable original tras una ampliación de fondos registrada en el presupuesto OPEX.
* **Rollback / Devolución de Obra (Restricción Operativa en Legacy):** Si bien la opción se encuentra presente en la bandeja de quiebres, **el equipo de GETEC no puede hacer uso de esta funcionalidad**, ya que en el sistema legacy está habilitada exclusivamente para dos (2) usuarios específicos configurados directamente en el código fuente (`Cobra::usuariosPuedeHacerRollback`). Su función técnica en el sistema consiste en cancelar las solicitudes de certificación/edición en quiebre, registrar el motivo justificativo y devolver el Itemplan al estado operativo `PRE-LIQUIDADO` (`idEstadoPlan = 9`) para corrección de partidas por la contrata.
* **Cancelación Unitaria de Solicitud:** Desestimar de forma atómica la solicitud en quiebre y limpiar la bandera presupuestal de la obra.
* **Liberación Administrativa Directa:** Mecanismo acelerado de contingencia para supervisores financieros con permisos de alta atribución.

#### Consideraciones de Modernización Arquitectónica y Seguridad:
* **Desacoplamiento de Rutas RPA Legacy:** Las rutas históricas nombradas como bots (`/getBandejaSolOpexRobotDespliegue`, `/liberarSolicitudOpexRobotRPADespliegue`) se consolidan en la arquitectura Target (Genesis / Spring Boot 3) bajo servicios REST estándar (`/api/v1/mas-despliegue/opex/quiebres/...`).
* **Sustitución de Listas Hardcoded por RBAC Dinámico:** Se erradican los arrays e identificadores de usuario embebidos en código (`Cobra::usuariosLiberarQuiebreAdm`, y los 2 usuarios configurados en `Cobra::usuariosPuedeHacerRollback`), reemplazándolos por scopes JWT granulares (`SCOPE_ADMIN_FINANCIERO_QUIEBRES`, `SCOPE_ROLLBACK_OBRA_QUIEBRES`).

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Actividad Operativa / Fase | Analista GETEC (Finanzas) | Gestor Integratel (TDP) | EECC (Contrata) | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Monitoreo y Filtrado de Quiebres OPEX** | **A / R** | I | - | **S** (Valida Permiso DB 337) |
| **2. Evaluación de Saldo Proyectado y Combinatoria** | **A / R** | C | - | **R** (Calcula Balance de Línea OPEX) |
| **3. Dictamen de Liberación (con o sin cambio de cuenta)** | **A / R** | I | - | **R** (Actualiza CECO/Cuenta y Transita) |
| **4. Devolución / Rollback de Obra a Pre-Liquidado** | **-** *(Opción visible en bandeja pero inhabilitada para GETEC)* | C | I | **R** *(Restringido en código legacy a 2 usuarios autorizados)* |
| **5. Cancelación Formal de Solicitud en Quiebre** | **A / R** | I | - | **R** (Marca Cancelado y Limpia Bandera) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Consulta Multicriterio"]
        start_node(["🟢 Inicio: Acceso a /getBandejaQuiebreOpex"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> check_permiso{"❓ ¿Cuenta con Permiso DB ID 337?"}
        check_permiso -- "No" --> redirect_denied["🔴 Bloquear Acceso / Redirigir"]
        check_permiso -- "Sí" --> check_b2b{"❓ ¿Filtro B2B Activo en Perfil?"}
        check_b2b -- "Solo B2B" --> lock_b2b["🔒 Fijar Promotor B2B Único"]
        check_b2b -- "Excluir B2B" --> exclude_b2b["🔓 Excluir Promotor B2B de Combos"]
        check_b2b -- "Estándar" --> load_filters["📋 Cargar Combos Gerencia, Promotor, Responsable"]
        lock_b2b --> load_filters
        exclude_b2b --> load_filters
        load_filters --> apply_filters["🔍 Aplicar Filtros y Clic en 'Mostrar Bandeja'"]
        apply_filters --> render_table["📊 Renderizar Grilla con Solicitudes OPEX en Quiebre"]
    end

    subgraph S2 ["2. Evaluación y Selección de Acción Resolutiva"]
        render_table --> select_action{"❓ ¿Acción Operativa Seleccionada?"}
        select_action -- "Liberar Solicitud" --> open_modal_lib["📋 Disparar POST /openModalLiberarSol"]
        select_action -- "Devolver Obra" --> prompt_devolucion["💬 Abrir Confirmación con Comentario de Rechazo"]
        select_action -- "Cancelar Solicitud" --> confirm_cancel["⚠️ Confirmar Cancelación de Solicitud"]
        select_action -- "Liberación Administrativa" --> confirm_lib_adm["⚡ Ejecutar Liberación Administrativa Directa"]
    end

    subgraph S3 ["3. Procesamiento Transaccional de Dictamen OPEX"]
        open_modal_lib --> check_tipo_sol{"❓ ¿Tipo de Solicitud?"}
        check_tipo_sol -- "Certificación (Tipo 3)" --> lock_change["🔒 Inhabilitar Cambio de Cuenta (Solo Liberar)"]
        check_tipo_sol -- "Creación / Edición" --> enable_change["🔓 Permitir CAMBIAR CUENTA o LIBERAR"]
        lock_change --> choose_opt
        enable_change --> choose_opt{"❓ ¿Modalidad Seleccionada?"}

        choose_opt -- "Cambiar Cuenta (Opción S)" --> check_subproy_mode{"❓ ¿Modo de Registro del Subproyecto?"}
        check_subproy_mode -- "Manual (flg=2)" --> input_manual["📝 Ingresar CECO, Cuenta, AF y Línea OPEX Manual"]
        check_subproy_mode -- "Regular (flg!=2)" --> select_grid["📋 Seleccionar Combinatoria desde Grilla #tb_cuenta_opex"]
        input_manual --> validate_inputs{"❓ ¿Datos Contables Completos?"}
        select_grid --> validate_selection{"❓ ¿Combinatoria Única Marcada?"}
        validate_inputs -- "No" --> alert_inputs["⚠️ Alerta: Complete CECO, Cuenta, AF y Línea"]
        validate_selection -- "No" --> alert_selection["⚠️ Alerta: Debe seleccionar una combinatoria"]
        validate_inputs -- "Sí" --> exec_lib_acc["⚙️ Ejecutar /liberarSolicitudOpexRobotRPADespliegue (Acción: S)"]
        validate_selection -- "Sí" --> exec_lib_acc

        choose_opt -- "Solo Liberar (Opción P)" --> exec_lib_std["⚙️ Ejecutar /liberarSolicitudOpexRobotRPADespliegue (Acción: P)"]

        prompt_devolucion --> check_comment{"❓ ¿Ingresó Comentario?"}
        check_comment -- "No" --> alert_comment["⚠️ Alerta: Debe ingresar comentario"]
        check_comment -- "Sí" --> exec_devolver["⚙️ Ejecutar /devolverObraQuiebreOpex"]

        confirm_cancel --> exec_cancel["⚙️ Ejecutar /cancelarSolicitudQuiebreDespliegue"]
        confirm_lib_adm --> exec_lib_adm["⚙️ Ejecutar /liberarQuiebreAdmOpex"]
    end

    exec_lib_acc --> refresh_grid["🔄 Actualizar Grilla y Notificar Éxito"]
    exec_lib_std --> refresh_grid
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
    participant UI as Consola Bandeja Quiebres OPEX (/getBandejaQuiebreOpex)
    participant Core as Backend HubLean (C_bandeja_presupuesto_oc_opex)
    participant ModelOpex as Modelo m_bandeja_presupuesto_oc_opex
    participant ModelPlan as Modelo m_planobra_pi
    participant ModelUtils as Modelo m_utils
    participant DB as Aurora PostgreSQL (DB)

    Note over GETEC,UI: Fase 1: Consulta y Filtrado de Solicitudes OPEX
    GETEC->>UI: 1. Ingresa a la Bandeja de Quiebres OPEX
    UI->>Core: 2. Petición GET /getBandejaQuiebreOpex
    Core->>Core: 3. Valida sesión activa y permiso DB ID 337
    Core->>ModelOpex: 4. updateCostoUltimaTransaccionOpex()
    Core->>ModelOpex: 5. getBandejaSolPdtPresupuesto(filtros)
    ModelOpex->>DB: 6. Consulta obras con flg_presupuesto_oc IN (1,2,3) y estado solicitud pendiente
    DB-->>ModelOpex: 7. Retorna registros con costo, Línea OPEX, CECO, Cuenta, AF y motivo
    ModelOpex-->>Core: 8. Retorna lista consolidada
    Core-->>UI: 9. Renderiza vista con filtros de cabecera y grilla de datos

    Note over GETEC,UI: Fase 2: Apertura de Modal y Selección de Combinatoria
    GETEC->>UI: 10. Clic en icono "Liberar Solicitud" (openModalLiberarSol)
    UI->>Core: 11. Petición POST /openModalLiberarSol (itemplan, codigoSolicitud)
    Core->>ModelOpex: 12. getCuentasOpexByItemplan(itemplan)
    ModelOpex->>DB: 13. Consulta combinatorias autorizadas y saldo proyectado de fase
    DB-->>ModelOpex: 14. Retorna combinatorias con CECO, Cuenta, AF y Disponible
    Core-->>UI: 15. Retorna tabla #tb_cuenta_opex y configuración del subproyecto
    UI-->>GETEC: 16. Despliega modal #modalLiberarSol con lista de combinatorias

    Note over GETEC,UI: Fase 3: Dictamen de Liberación con Cambio de Cuenta
    GETEC->>UI: 17. Selecciona "CAMBIAR CUENTA", marca una combinatoria y pulsa "Aceptar"
    UI->>Core: 18. Petición POST /liberarSolicitudOpexRobotRPADespliegue (itemplan, codigoSolicitud, newCeco, newCuenta, newAF, accion='S')
    Core->>DB: 19. Inicia transacción trans_begin()
    opt Contrato Padre SBE (id_contrato_padre == 1)
        Core->>ModelPlan: 20. getIdProductoByCuenta(newCuenta) [SELECT id_producto FROM cuenta_x_producto WHERE cuenta = :newCuenta]
        ModelPlan-->>Core: 21. Retorna newIdProducto homólogo (ej. 5000045046)
    end
    Core->>ModelOpex: 22. updateSolicitudesPdt(ceco, cuenta, af, idlineaopex)
    Core->>ModelUtils: 23. insertLogBandejaQuiebre(tipo_log='LIBERADO')
    Core->>ModelOpex: 24. updatePlanobra(flg_presupuesto_oc=null, flg_liberacion=1)
    Core->>ModelOpex: 25. updateTipiCoderxResponsable(null, null)
    Core->>DB: 26. Confirma transacción trans_commit()
    Core-->>UI: 27. Retorna éxito y grilla actualizada
    UI-->>GETEC: 28. Muestra confirmación de liberación exitosa

    Note over GETEC,UI: Fase 4: Devolución / Rollback de Obra OPEX (Restricción: visible en grilla pero restringida a 2 usuarios en código - No GETEC)
    opt Devolución de Obra a Pre-Liquidado (Solo usuarios autorizados en código legacy)
        GETEC->>UI: 29. Clic en icono "Rollback de Obra" (devolverObra - ejecutado solo por usuario autorizado)
        UI-->>GETEC: 30. Despliega prompt exigiendo comentario justificativo
        GETEC->>UI: 31. Ingresa comentario y confirma
        UI->>Core: 32. Petición POST /devolverObraQuiebreOpex (codigoSolicitud, itemplan, comentario)
        Core->>DB: 33. Inicia transacción trans_begin()
        Core->>ModelUtils: 34. actualizarSolicitudOpex(estado=3, 'CANCELADO DESDE QUIEBRE')
        opt Cancelación concurrente de solicitud vinculada
            Core->>ModelUtils: 35. actualizarSolicitudOpex(solicitudHermana, estado=3, 'CANCELADO DESDE QUIEBRE')
        end
        Core->>ModelUtils: 36. insertLogDevolucionObra(origen=5, comentario)
        Core->>ModelOpex: 37. updatePlanobra(idEstadoPlan=9, flg_presupuesto_oc=null, descripcion='ROLLBACK...')
        Core->>DB: 38. Confirma transacción trans_commit()
        Core-->>UI: 39. Notifica devolución conforme y recarga bandeja
    end
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Filtros y Controles de Cabecera
| Control UI | Selector DOM / Name | Tipo Funcional | Valores Admisibles / Origen | Comportamiento y Validación |
|---|---|---|---|---|
| **Filtro Gerencia** | `#cmbGerencia` | Select2 Múltiple | Catálogo de Gerencias activas | Filtra obras vinculadas a la gerencia técnica responsable. |
| **Filtro Promotor** | `#cmbPromotor` | Select2 Múltiple | Catálogo de Promotores comerciales | Condicionado por privilegios del usuario: si posee `VIEW_ONLY_B2B` se bloquea fijando el promotor B2B; si posee `VIEW_ALL_DATA_EXCEPT_B2B` excluye B2B. |
| **Filtro Responsable** | `#cmbResponsable` | Select2 Múltiple | Catálogo de Gestores de Obra | Filtra por el gestor responsable asignado en Más Despliegue. |
| **Botón Mostrar Bandeja** | `#btnBuscar` | Botón Acción | Texto: "Mostrar Bandeja" | Ejecuta la función `filtrarTabla()`, disparando el endpoint POST `/getBandejaSolOpexRobotDespliegue` y refrescando la grilla. |
| **Botón Liberación Masiva** | `#btnLiberar` | Botón Acción | Texto: "Liberación Masiva" | Ejecuta `goToLiberacionMasiva(2)`, abriendo en nueva pestaña la consola `/LiberacionMasivaQuiebre/get?origen=2`. |

### 3.2 Grilla de Resultados (`#data-table`)
La grilla de resultados expone 26 columnas oficiales de análisis operativo y financiero de gasto corriente:

| # | Columna | Origen / Campo BD | Descripción Funcional de Negocio |
|---|---|---|---|
| 1 | **ACCIÓN** | Dinámico (Iconos) | Botones de acción contextual según estado y rol: (1) **Liberar Solicitud** (`flg_presupuesto_oc IN (1, 2, 3)`), (2) **Rollback de Obra** (obras en `EN CERTIFICACIÓN` con solicitudes 2 o 3, restringido a perfiles autorizados), (3) **Descargar Acta PDF** (`getActaCertificacion` para solicitudes 2 o 3), (4) **Liberación Administrativa Directa** (atribución especial GETEC), y (5) **Cancelar Solicitud** (suprimido en UI legacy `#20240424-000003`, expuesto vía API RBAC). |
| 2 | **GESTOR** | `usuario.nombres` | Nombre del gestor que registró la obra. |
| 3 | **ITEMPLAN** | `planobra.itemplan` | Código identificador unívoco de la obra (13 caracteres). |
| 4 | **SOLICITUD** | `solicitud.codigo_solicitud` | Código de solicitud de compra (`YYYY-MM-XXXXX`). |
| 5 | **FECHA QUIEBRE** | `planobra.fecha_rechazo` | Timestamp de derivación a quiebre presupuestal. |
| 6 | **RESPONSABLE** | `tb_reporte_situacion_obra.responsable_quiebre` | Responsable asignado para la atención del quiebre. |
| 7 | **USUARIO QUIEBRE** | `usuario.nombre` | Usuario que derivó la obra a quiebre. |
| 8 | **TRANSACCION** | `tipo_pc` | Tipo de operación: `CREACION OC`, `EDICION OC`, `CERTIFICACION OC` o `ANULA POS OC`. |
| 9 | **ESTADO** | `solicitud_estado.descripcion` | Estado de la solicitud (típicamente `PENDIENTE`). |
| 10 | **GERENCIA** | `gerencia.gerenciaDesc` | Gerencia del proyecto. |
| 11 | **PROMOTOR** | `promotor.nom_promotor` | Promotor comercial asociado. |
| 12 | **PROYECTO** | `proyecto.proyectoDesc` | Catálogo de proyecto OPEX. |
| 13 | **SUBPROYECTO** | `subproyecto.subProyectoDesc` | Tipología específica del subproyecto. |
| 14 | **CM** | `contrato.contrato_marco` | Código de Contrato Marco vigente. |
| 15 | **EE.CC.** | `empresacolab.empresaColabDesc` | Empresa colaboradora contratista adjudicada. |
| 16 | **OC** | `solicitud.orden_compra` | Número oficial de OC generado en SAP. |
| 17 | **IMPORTE OC** | `ixs.costo_unitario_mo` | Importe cotizado o liquidado de la orden. |
| 18 | **IMPORTE FINAL** | `utoc.costo_unitario_mo` | Costo consolidado de la última transacción atendida. |
| 19 | **LINEA OPEX** | `lineaopex.descripcion` | Denominación de la línea presupuestaria de gasto operativo. |
| 20 | **CECO** | `solicitud.ceco` | Centro de Costos contable asignado en SAP. |
| 21 | **CUENTA** | `solicitud.cuenta` | Cuenta contable operativa de imputación. |
| 22 | **AF** | `solicitud.area_funcional` | Área funcional asociada al gasto. |
| 23 | **MOTIVO** | `motivo.motivoDesc` | Causa oficial del quiebre (ej. Quiebre de Línea OPEX, Falta de Fondos). |
| 24 | **COMENTARIO** | `planobra.comentarioQuiebre` | Justificación técnica registrada al momento del rechazo. |
| 25 | **ULT. FEC. REG. ROBOT**| `log_tramas_rpa_oc.fechaRobot` | Última fecha en que un proceso batch/robot interactuó con la solicitud. |
| 26 | **MOTIVO ROBOT** | `log_tramas_rpa_oc.comentario` | Observación técnica devuelta por la interfaz con SAP. |

### 3.3 Catálogo de Modales y Formularios de Acción

#### Modal: Liberar Solicitud OPEX (`#modalLiberarSol`)
* **Propósito:** Permitir al analista de GETEC liberar la solicitud de compra, seleccionando si se mantiene la imputación contable o si se asigna una nueva combinatoria autorizada.
* **Controles Internos:**
  * **Selector de Acción (`radioOpcion`):**
    * Opción `S` (`#radioC`, CAMBIAR CUENTA): Muestra el contenedor `#contCuenta`. En solicitudes de certificación (`tipo_solicitud == 3`) este control se oculta automáticamente.
    * Opción `P` (`#radioL`, LIBERAR): Oculta `#contCuenta` y limpia los campos contables.
  * **Campos Descriptivos de Obra:** `#inputItemplan` (readonly), `#inputFase` (readonly).
  * **Comportamiento por Modo de Subproyecto:**
    * **Modo Regular (`flg_reg_item_capex_opex != 2`):** Muestra el contenedor `#contCombinatorias` con la tabla `#tb_cuenta_opex`. Los campos `#inputLineaOpex`, `#inputCeco`, `#inputCuenta` y `#inputAreaFuncional` permanecen en solo lectura y se pueblan automáticamente al marcar un checkbox (`chx_...`) de la grilla.
    * **Modo Manual (`flg_reg_item_capex_opex == 2`):** Oculta `#contCombinatorias`, habilita la edición de los inputs `#inputCeco`, `#inputCuenta` e `#inputAreaFuncional`, y despliega el selector `#cmbLineaOpex` para elegir la línea correspondiente.
* **Tabla de Combinatorias Autorizadas (`#tb_cuenta_opex`):**
  * Columnas: `CECO`, `CUENTA`, `AREA FUNCIONAL`, `FASE`, `PRESUPUESTO`, `DISP. PROYECTADO`, `LINEA OPEX`, `ACCIÓN` (checkbox de selección).
  * Al marcar un checkbox, la fila se resalta en verde (`#aee4ae`) y se desmarcan automáticamente las demás filas, garantizando selección unívoca.
* **Botón de Acción:** Botón "Aceptar", invoca `liberarSolicitud()`.

#### Prompt de Devolución / Rollback de Obra (SweetAlert)
* **Propósito:** Confirmar la cancelación de solicitudes OPEX en quiebre y devolver la obra al estado previo de pre-liquidación.
* **Controles Internos:**
  * **Área de Texto Comentario (`#comentarioText`):** Campo `textarea` obligatorio, con longitud máxima de 512 caracteres, para asentar la justificación formal del rollback.
* **Botón de Acción:** Confirmación "SI", invoca `devolverObraQuiebreOpex`.

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Expiración de sesión de usuario autenticado | `MSG-MAS-QBO-001` | `$idUsuario == null` / `redirect('login')` | SEGURIDAD / RBAC | Redirección inmediata a login | "Su sesión ha expirado, ingrese nuevamente al sistema." |
| Usuario sin permiso DB ID 337 asignado | `MSG-MAS-QBO-002` | `$result['hasPermiso'] == false` | SEGURIDAD / RBAC | Bloqueo de acceso a la bandeja | "Acceso denegado: no cuenta con privilegios para la Bandeja de Quiebres OPEX." |
| Intento de liberar sin seleccionar modalidad | `MSG-MAS-QBO-003` | `optionRadioGlobal == null` | ANALISTA GETEC | Bloqueo preventivo en modal | "Debe seleccionar una acción para guardar." |
| Campos contables vacíos en cambio de cuenta | `MSG-MAS-QBO-004` | `newCuenta == null \|\| newCeco == null` | ANALISTA GETEC | Bloqueo preventivo en modal | "Debe ingresar una cuenta, CECO y área funcional para guardar." |
| Línea OPEX no seleccionada en modo manual | `MSG-MAS-QBO-005` | `idLineaOpex == null` (flg=2) | ANALISTA GETEC | Bloqueo preventivo en modal | "Debe seleccionar una linea opex para guardar." |
| Ninguna combinatoria marcada en grilla regular | `MSG-MAS-QBO-006` | `arrayNewCuenta.length == 0` | ANALISTA GETEC | Bloqueo preventivo en modal | "No hay cuenta nueva a asignar." |
| Selección múltiple de combinatorias | `MSG-MAS-QBO-007` | `arrayNewCuenta.length > 1` | ANALISTA GETEC | Bloqueo preventivo en modal | "Solo se puede asignar una cuenta." |
| Omisión de comentario en devolución de obra | `MSG-MAS-QBO-008` | `comentario == null \|\| comentario == ""` | ANALISTA GETEC | Bloqueo de confirmación en prompt | "Debe Ingresar un comentario!" |
| Inconsistencia o ausencia de código de solicitud/Itemplan | `MSG-MAS-QBO-009` | `codigoSolicitud == null \|\| itemplan == null` | SOPORTE HUBLEAN | Interrupción de transacción | "No se encontró el código de solicitud o Itemplan." |
| Cuenta sin producto asociado en Contrato Padre SBE (id_contrato_padre = 1) | `MSG-MAS-QBO-010` | `newIdProducto == null` (`cuenta_x_producto`) | ANALISTA GETEC | Bloqueo transaccional de BD | "No se encontró el id producto asociado a la cuenta." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-003` (Datos Mandatorios para Atención de Creación de OC por GETEC):** La resolución y liberación del quiebre habilita la solicitud para su atención en SAP mediante la conciliación de Cesta, Orden de Compra y Monto SAP imputados contra la combinatoria OPEX autorizada.
* **`RN-MAS-010` (Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX):** Rige estrictamente para solicitudes bajo modalidad de gasto operativo (**OPEX**), validando la coherencia entre Centro de Costos (CECO), Cuenta Contable, Área Funcional y Línea OPEX, prohibiendo la captura de elementos PEP.
* **`RN-MAS-022` (Disponibilidad Presupuestal OPEX):** El quiebre presupuestal se produce cuando la Línea OPEX de la fase no cuenta con saldo disponible proyectado suficiente. La reasignación de cuenta exige verificar que la nueva combinatoria posea balance positivo (`disponible_proyectado >= costo_requerido`).
* **`RN-MAS-024` (Consistencia Contable OPEX y Unicidad de OC):** Toda solicitud liberada debe vincularse a una combinación autorizada en `subproyecto_lineaopex_combinatoria` para la fase activa del Itemplan, limpiando la bandera de quiebre (`flg_presupuesto_oc = NULL`) y seteando `flg_liberacion = 1`.
* **`RN-MAS-028` (Bifurcación de Solicitudes y Derivación a Bandeja de Quiebres):** Las solicitudes de creación, edición o certificación derivadas a quiebre durante la validación o atención presupuestal quedan pausadas hasta que GETEC dictamine su liberación con o sin cambio de cuenta o su devolución a pre-liquidación.
* **`RN-GLO-001` (Secuencia Obligatoria de Estados del Itemplan):** El rollback de obra retrotrae el ciclo de vida del Itemplan desde su estado actual de contingencia o `EN CERTIFICACIÓN` (`idEstadoPlan = 22`) al estado formal **`PRE-LIQUIDADO`** (`idEstadoPlan = 9`), permitiendo a la contrata corregir cantidades ejecutadas sin quebrar la trazabilidad cronológica.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo RBAC/JWT):** Toda consulta y mutación transaccional en la bandeja exige autenticación JWT válida y permisos asignados al rol de finanzas y gestión económica de Más Despliegue.

---

## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Filtrado Multicriterio de Solicitudes en Quiebre OPEX
* **Propósito Operativo:** Permitir al analista de GETEC consultar, filtrar y monitorear todas las solicitudes de OC OPEX que presentan déficit de fondos o inconsistencias contables.
* **Criterios de Entrada:** Filtros opcionales por Gerencia (`cmbGerencia`), Promotor (`cmbPromotor`) y Responsable (`cmbResponsable`), con control de visibilidad B2B.
* **Lógica de Decisión y Reglas de Negocio:** Sincronizar el último costo liquidado de la orden. Filtrar solicitudes en condición de quiebre presupuestal pendientes de atención. Cruzar con los catálogos autorizados de combinatorias de línea OPEX y fase activa para exhibir la Línea OPEX, Centro de Costos (CECO), Cuenta Contable y Área Funcional asignados.
* **Resultado y Efecto de Negocio:** Despliegue de la grilla interactiva `#data-table` con las 26 columnas de análisis operativo.
* 📌 *Traza Legacy de Verificación:* Endpoint `/getBandejaSolOpexRobotDespliegue` -> `C_bandeja_presupuesto_oc_opex::filtrarTabla()`.

#### Capacidad 2: Dictamen de Liberación Presupuestal y Reasignación Contable OPEX
* **Propósito Operativo:** Autorizar la reactivación de una solicitud en quiebre, permitiendo opcionalmente reasignar el CECO, Cuenta Contable, Área Funcional y Línea OPEX hacia una combinatoria con saldo disponible.
* **Criterios de Entrada:** Identificador del Itemplan, código de solicitud, indicador de acción (`S` para cambio de cuenta, `P` para mantener cuenta), y datos de la nueva combinatoria.
* **Lógica de Decisión y Reglas de Negocio:**
  * Si la acción es `S` (CAMBIAR CUENTA): Validar que los atributos contables no sean nulos (`MSG-MAS-QBO-004`). Si el subproyecto es de modalidad regular, asociar la combinatoria seleccionada en la grilla de cuentas OPEX autorizadas. Si el contrato marco padre de la obra corresponde a **SBE** (`id_contrato_padre = 1`), derivar y vincular obligatoriamente el producto contable homólogo (`id_producto`) consultando la tabla maestra relacional `cuenta_x_producto` según la nueva cuenta contable (`newCuenta`, ej. cuenta `6220103000` $\rightarrow$ producto `5000045046`); si la cuenta carece de correspondencia en el catálogo maestro, se interrumpe la transacción emitiendo la alerta `MSG-MAS-QBO-010`.
  * Actualizar la solicitud de compra OPEX con la nueva estructura contable (CECO, Cuenta Contable, Área Funcional y Línea OPEX).
  * Limpiar la marca de quiebre presupuestal de la obra, marcar la condición de liberación conforme y asentar el usuario y timestamp de liberación.
  * Desestimar tipificaciones temporales pendientes en el seguimiento del Itemplan.
  * Registrar la trazabilidad y auditoría de la liberación (asentando el usuario responsable, timestamp, modalidad aplicada —'LIBERAR Y CAMBIAR CUENTA' o 'SOLO LIBERAR'— y la combinatoria asignada) en la bitácora histórica de seguimiento de solicitudes y quiebres.
* **Resultado y Efecto de Negocio:** La solicitud queda formalmente habilitada y disponible para ser procesada en la consola de atención masiva OPEX (`/upMasiOcMenOpex`).
* 📌 *Traza Legacy de Verificación:* Endpoint `/liberarSolicitudOpexRobotRPADespliegue` -> `C_bandeja_presupuesto_oc_opex::liberarSolicitudOpexRobotRPA()`.

#### Capacidad 3: Consulta y Validación Dinámica de Combinatorias de Línea OPEX
* **Propósito Operativo:** Proporcionar al modal de liberación la lista actualizada de combinatorias contables autorizadas para el Itemplan junto con sus saldos proyectados.
* **Criterios de Entrada:** Identificador del Itemplan y código de solicitud.
* **Lógica de Decisión y Reglas de Negocio:** Consultar `getCuentasOpexByItemplan(itemplan)`. Si la solicitud es de certificación (`tipo_solicitud == 3`), bloquear e inhabilitar la opción de cambio de cuenta. Retornar la grilla `#tb_cuenta_opex` formateada para selección unívoca.
* **Resultado y Efecto de Negocio:** Despliegue de la tabla de combinatorias dentro de `#modalLiberarSol`.
* 📌 *Traza Legacy de Verificación:* Endpoint `/openModalLiberarSol` -> `C_bandeja_presupuesto_oc_opex::openModalLiberarSol()`.

#### Capacidad 4: Devolución y Rollback de Obra OPEX a Estado Pre-Liquidado
* **Propósito Operativo:** Retrotraer una obra en quiebre no subsanable hacia la bandeja de validación técnica de Integratel, cancelando las solicitudes pendientes para que la contrata ajuste partidas.
* **Restricción Operativa Legacy:** Aunque la opción y el icono de devolución se muestran en la grilla de la Bandeja de Quiebres OPEX, **el equipo de GETEC no puede hacer uso de esta funcionalidad**. En el sistema legacy se encuentra habilitada de manera exclusiva para dos (2) usuarios configurados directamente en el código fuente (`Cobra::usuariosPuedeHacerRollback`). En la arquitectura Target, esta operación se gestionará mediante el scope de seguridad granular `SCOPE_ROLLBACK_OBRA_QUIEBRES`.
* **Criterios de Entrada:** Código de solicitud, Itemplan y comentario obligatorio de rechazo (máximo 512 caracteres) ejecutado por un usuario con privilegio explícito.
* **Lógica de Decisión y Reglas de Negocio:** Validar comentario no vacío (`MSG-MAS-QBO-008`). En una transacción atómica:
  * Cancelar la solicitud activa marcando estado `CANCELADO` (`estado = 3`), usuario responsable, timestamp de cancelación y motivo `"CANCELADO DESDE QUIEBRE"`.
  * Cancelar concurrentemente la solicitud hermana acoplada (si se devuelve una certificación tipo 3, cancela la edición tipo 2 vía `getInfoEdicion`; si se devuelve una edición tipo 2, cancela la certificación tipo 3 vía `getInfoCertificacion`).
  * Asentar la justificación en la bitácora histórica de devoluciones de obra (origen `5`).
  * Transicionar el ciclo de vida del Itemplan desde su estado actual de contingencia (`EN CERTIFICACIÓN` - `idEstadoPlan = 22`) hacia **`PRE-LIQUIDADO`** (`idEstadoPlan = 9`), limpiando la marca de quiebre presupuestal y asentando en la descripción: `"ROLLBACK DESDE BANDEJA DE QUIEBRES OPEX : " . $comentario`.
* **Resultado y Efecto de Negocio:** La obra retorna a la bandeja de validación técnica de Integratel (`/bandejaValida`), permitiendo a la EECC re-liquidar partidas.
* 📌 *Traza Legacy de Verificación:* Endpoint `/devolverObraQuiebreOpex` -> `C_bandeja_presupuesto_oc_opex::devolverObraQuiebreOpex()`.

#### Capacidad 5: Cancelación Unitaria de Solicitud en Quiebre OPEX
* **Propósito Operativo:** Desestimar y anular una solicitud de OC OPEX que ha quedado improcedente dentro del circuito de quiebres.
* **Criterios de Entrada:** Código de solicitud e Itemplan.
* **Lógica de Decisión y Reglas de Negocio:** Registrar el evento en la bitácora de auditoría de quiebres con tipo `'LIBERADO POR CANCELAR SOLICITUD'`, limpiar la condición de quiebre de la obra y transitar la solicitud a estado `CANCELADO` (`estado = 3`).
* **Nota Operativa de Evolución:** En el sistema legacy, el botón de acción en la grilla fue suprimido mediante ticket `#20240424-000003` para evitar cancelaciones descontroladas por usuarios operativos; no obstante, la capacidad a nivel de backend y servicio REST permanece como facultad administrativa controlada bajo scope de seguridad RBAC.
* **Resultado y Efecto de Negocio:** Baja formal de la solicitud sin afectar el estado macro del Itemplan.
* 📌 *Traza Legacy de Verificación:* Endpoint `/cancelarSolicitudQuiebreDespliegue` -> `C_bandeja_presupuesto_oc_opex::cancelarSolicitudOpexQuiebre()`.

#### Capacidad 6: Liberación Administrativa Directa de Solicitud OPEX
* **Propósito Operativo:** Permitir a usuarios de supervisión financiera ejecutar la liberación acelerada de una solicitud OPEX sin requerir interacción con formularios modales.
* **Criterios de Entrada:** Código de solicitud e Itemplan.
* **Lógica de Decisión y Reglas de Negocio:** Validar privilegios RBAC de supervisión financiera. Ejecutar la habilitación directa de la solicitud de quiebre y registrar log con comentario `"ADMINISTRATIVO"`.
* **Resultado y Efecto de Negocio:** Liberación inmediata de la solicitud de quiebre.
* 📌 *Traza Legacy de Verificación:* Endpoint `/liberarQuiebreAdmOpex` -> `C_bandeja_presupuesto_oc_opex::liberarQuiebreAdmOpex()`.

### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
Esta consola es la compuerta de desahogo y regularización previa para dos grandes procesos del ciclo de vida de Más Despliegue:
1. **Consola de Atención Masiva OPEX (`/upMasiOcMenOpex`):** Las solicitudes liberadas pierden la marca de quiebre y quedan inmediatamente disponibles para ser importadas en los lotes de atención de Cestas y OCs emitidas por SAP.
2. **Bandeja de Validación y Liquidación de Obra (`/bandejaValida`):** Las obras devueltas mediante rollback retornan al estado `PRE-LIQUIDADO`, permitiendo al Gestor Integratel y a la Contrata acordar el reajuste de partidas y generar una nueva solicitud con montos acordes a la Línea OPEX disponible.

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST / BDD)

* **Escenario 1: Liberación Exitosa de Solicitud con Reasignación de Cuenta OPEX (Happy Path):**
  * **Dado que** una solicitud de creación de OC OPEX se encuentra en quiebre por falta de saldo en su Línea OPEX,
  * **Cuando** el analista de GETEC abre el modal de liberación, selecciona la opción "CAMBIAR CUENTA", marca una combinatoria con saldo proyectado positivo y pulsa "Aceptar",
  * **Entonces** el sistema actualiza el CECO, Cuenta, Área Funcional y Línea OPEX de la solicitud, limpia la bandera `flg_presupuesto_oc`, setea `flg_liberacion = 1`, registra la auditoría y remueve la fila de la bandeja.

* **Escenario 2: Restricción de Cambio de Cuenta en Solicitudes de Certificación:**
  * **Dado que** el analista abre el modal de liberación para una solicitud de tipo Certificación (`tipo_solicitud == 3`),
  * **Cuando** se despliega la interfaz modal `#modalLiberarSol`,
  * **Entonces** el sistema oculta la opción "CAMBIAR CUENTA", marca de forma fija la opción "LIBERAR" y restringe la operación a la confirmación de fondos existentes sin alterar la combinatoria contable.

* **Escenario 3: Bloqueo de Liberación por Omisión de Selección de Combinatoria:**
  * **Dado que** el analista ha seleccionado la opción "CAMBIAR CUENTA" en un subproyecto regular,
  * **Cuando** intenta pulsar "Aceptar" sin haber marcado ninguna combinatoria en la tabla `#tb_cuenta_opex`,
  * **Entonces** el sistema detiene el avance y muestra la advertencia `"No hay cuenta nueva a asignar."` (`MSG-MAS-QBO-006`).

* **Escenario 4: Rollback Exitoso de Obra OPEX hacia Estado Pre-Liquidado:**
  * **Dado que** una solicitud de edición o certificación OPEX se encuentra en quiebre no subsanable en estado `EN CERTIFICACIÓN` (`idEstadoPlan = 22`), y es gestionada por un usuario con permiso explícito (restringido en legacy a 2 usuarios en código; en Target mediante `SCOPE_ROLLBACK_OBRA_QUIEBRES`),
  * **Cuando** el usuario autorizado hace clic en la acción "Rollback de Obra", ingresa la justificación en el prompt y confirma la operación,
  * **Entonces** el sistema cancela la solicitud de compra (y su solicitud hermana acoplada si existiese), transiciona el Itemplan al estado **`PRE-LIQUIDADO`** (`idEstadoPlan = 9`), registra el log con origen `5` en `tb_log_devoluciones_obra` y recarga la bandeja.

* **Escenario 5: Bloqueo de Rollback por Omisión de Comentario Justificativo:**
  * **Dado que** el usuario autorizado pulsa la acción de devolución de obra,
  * **Cuando** confirma el diálogo sin ingresar ningún texto en el campo de comentario,
  * **Entonces** el sistema bloquea el envío y despliega la alerta `"Debe Ingresar un comentario!"` (`MSG-MAS-QBO-008`).

### 6.4 Matriz de Trazabilidad a Historias de Usuario (INVEST)

| Subflujo / Capacidad Origen | Código de Historia | Título Oficial de la Historia | Bounded Context | Tipo de Historia | Entregable / Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Capacidad 1: Consulta y Filtrado Multicriterio** | `HU-MAS-043` | Bandeja de Consulta y Filtrado Multicriterio de Solicitudes en Quiebre OPEX con Imputación Contable y Gobernanza B2B | `atencion_orden_compra` | Consulta y Visualización | `04_borradores/HU-MAS-043/` (`Draft`) |
| **Capacidad 2: Dictamen de Liberación Presupuestal** | `HU-MAS-044` | Dictamen de Liberación Presupuestal y Reasignación Contable OPEX con Vinculación SBE | `atencion_orden_compra` | Formulario / Mutación Atómica | `04_borradores/HU-MAS-044/` (`Draft`) |
| **Capacidad 3: Consulta Dinámica de Combinatorias** | `HU-MAS-045` | Inspección Modal y Selección Unívoca de Combinatorias de Línea OPEX con Saldos Proyectados | `atencion_orden_compra` | Consulta / Selección Modal | `04_borradores/HU-MAS-045/` (`Draft`) |
| **Capacidad 4: Devolución y Rollback de Obra** | `HU-MAS-046` | Devolución y Rollback Transaccional de Obra OPEX a Estado Pre-Liquidado | `atencion_orden_compra` | Dictamen / Transición de Estado | `04_borradores/HU-MAS-046/` (`Draft`) |
| **Capacidad 5: Cancelación Unitaria de Solicitud** | `HU-MAS-047` | Cancelación Atómica y Desvinculación de Solicitud de OC en Quiebre OPEX | `atencion_orden_compra` | Mutación / Cancelación Atómica | `04_borradores/HU-MAS-047/` (`Draft`) |
| **Capacidad 6: Liberación Administrativa Directa** | `HU-MAS-048` | Liberación Administrativa Directa de Solicitud en Quiebre OPEX | `atencion_orden_compra` | Mutación / Atribución Especial | `04_borradores/HU-MAS-048/` (`Draft`) |

