---
flow_id: "FLUJO-MAS-ADM-OC-BANDEJA-GRUPAL"
name: "Flujo Administrativo: Bandeja de Orden de Compra Grupal (/SolicitudOcBolsa/getBandeja)"
domain: "mas_despliegue"
subdomain: "administrativo"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-134"
  child_stories:
    - "HU-MAS-088"
    - "HU-MAS-089"
    - "HU-MAS-090"
    - "HU-MAS-091"
  antecessor_stories: []
  successor_stories:
    - "HU-MAS-ADM-046"
    - "HU-MAS-ADM-048"
legacy_trace:
  route: "SolicitudOcBolsa/getBandeja"
  permission_db_id: 452
  controller: "controllers/cf_solicitud_oc_bolsa/C_consulta_solicitud_oc_bolsa.php"
  view: "views/vf_solicitud_oc_bolsa/v_consulta_solicitud_oc_bolsa.php"
  module_js:
    - "https://cdnjs.cloudflare.com/ajax/libs/axios/1.6.8/axios.min.js"
    - "public/jquery.numeric/jquery.numeric-min.js"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-011"
  - "RN-MAS-013"
  - "RN-MAS-020"
  - "RN-MAS-021"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo Administrativo: Bandeja de Orden de Compra Grupal (`/SolicitudOcBolsa/getBandeja`)

> **Identificador:** `FLUJO-MAS-ADM-OC-BANDEJA-GRUPAL`  
> **Propósito Operativo:** Consola central de monitoreo, consulta multicriterio, auditoría jerárquica de obras hijas, inspección de trazabilidad y desvío preventivo a quiebres para solicitudes de Órdenes de Compra en modalidad de Bolsa / Itemplan Grupal para obras de Planta Interna y Despliegue Móvil en Más Despliegue.  
> **Ruta Legacy de Acceso:** `/SolicitudOcBolsa/getBandeja` (Permiso DB: `452` - *Bandeja Orden Compra Grupal*, Módulo Padre DB: `451` - *Orden De Compra IP Grupal*)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Administrativo / Certificación y Compras  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Proveer al **Gestor Móvil de Telefónica / Integratel** y al equipo financiero de **GETEC** una interfaz unificada para supervisar el estado de tramitación de las solicitudes de Órdenes de Compra generadas en modalidad de **Bolsa de Compras (Itemplan Grupal)**.

El módulo administra el ciclo de vida de las solicitudes activas regulares (`flg_quiebre = 0`) sobre las entidades `solicitud_oc_bolsa` y `planobra_bolsa`:
1. **Consulta Multicriterio Paginada (`/SolicitudOcBolsa/listar`):** Búsqueda y filtrado serverSide por Código de Solicitud, Itemplan Grupal Contenedor y Estado de Solicitud, mostrando importes monetarios consolidados, cantidad de obras individuales agrupadas, proveedor, contrato marco, cesta y OC asignadas por SAP.
2. **Auditoría Jerárquica de Obras Hijas (`ItemplanBolsa/getDetalleIpHijosByIpBolsa`):** Despliegue en ventana modal (`#modalDetalleHijos`) del desglose partida por partida y costo de Mano de Obra (MO) de todos los Itemplans hijos subordinados a la bolsa, detallando su imputación contable (PEP nivel 2 para CAPEX; CECO, Cuenta, Área Funcional y Línea OPEX para OPEX), con sumatoria en tiempo real y advertencia visual para obras canceladas (`idEstadoPlan = 6`).
3. **Trazabilidad y Log de Movimientos (`ItemplanBolsa/getDetalleLogSolBySolicitud`):** Inspección cronológica inmutable en modal (`#modalLogMovimiento`) de cada mutación de estado, usuario ejecutor, fecha de registro y comentarios auditados en `log_solicitud_oc_bolsa`.
4. **Desvío Preventivo a Quiebre Presupuestal (`SolicitudBolsa/enviarQuiebre`):** Capacidad operativa para retener solicitudes en estado `PENDIENTE` ante insuficiencia de saldo o inconsistencias administrativas, tipificando el motivo del catálogo de bolsa (`flg_tipo = 7`) e ingresando justificación obligatoria para derivarla a la Bandeja de Quiebres Grupales (`flg_quiebre = 1`).
5. **Navegación Contextual hacia Atención:** Habilitación del enlace de despacho hacia la interfaz de Atención Masiva (`atencionMasiva?tipoSol=X`) exclusivamente cuando la solicitud se encuentra en estado `PENDIENTE`.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Gestor Móvil Telefónica / Integratel (`idPerfil IN [57, 4, 53]`) | Analista GETEC (Finanzas) | HubLean (Sistema Orquestador) | SAP ERP (Sistema Financiero) |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso y Validación de Privilegios RBAC (452)** | **A / R** | C | **S** (Valida Permiso DB 452) | - |
| **2. Consulta y Filtrado de Solicitudes Activas** | **A / R** | C | **R** (Query Paginado con flg_quiebre = 0) | - |
| **3. Auditoría de Desglose de Obras Hijas** | **A / R** | C | **R** (Calcula Sumatoria y PEPs/CECO) | - |
| **4. Inspección de Log de Movimientos Histórico** | **A / R** | I | **R** (Recupera log_solicitud_oc_bolsa) | - |
| **5. Desvío Preventivo a Quiebre Presupuestal** | **A / R** | I | **R** (Actualiza flg_quiebre = 1 Atómico) | - |
| **6. Derivación hacia Atención Masiva** | I | **A / R** | **R** (Redirige a atencionMasiva) | I |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Control de Acceso RBAC"]
        start_node(["🟢 Inicio: Acceso a /SolicitudOcBolsa/getBandeja"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> check_permiso{"❓ ¿Cuenta con Permiso DB ID 452?"}
        check_permiso -- "No" --> redirect_denied["🔴 Bloquear Acceso / Redirigir a Login"]
        check_permiso -- "Sí" --> render_view["📋 Renderizar Vista: v_consulta_solicitud_oc_bolsa"]
    end

    subgraph S2 ["2. Carga y Filtros de Búsqueda"]
        render_view --> load_estados["⚙️ Invocar SolicitudOcBolsa/getAllEstadoSol"]
        load_estados --> render_filters["📊 Poblar Selector cmbEstado y Controles"]
        render_filters --> apply_filters["👆 Aplicar Filtros (txtCodigoSolicitud, txtIpBolsa, cmbEstado)"]
        apply_filters --> click_search["👆 Clic en Consultar (btnBuscar)"]
        click_search --> fetch_data["⚙️ Invocar POST /SolicitudOcBolsa/listar (flg_quiebre = 0)"]
        fetch_data --> render_table["📊 Renderizar Grilla: table-consulta (ServerSide)"]
    end

    subgraph S3 ["3. Acciones por Fila y Modales Operativos"]
        render_table --> user_action{"❓ ¿Acción Seleccionada en Fila?"}

        user_action -- "Ver Hijos (btn-ver)" --> open_modal_hijos["📋 Invocar ItemplanBolsa/getDetalleIpHijosByIpBolsa"]
        open_modal_hijos --> render_hijos["📊 Desplegar modalDetalleHijos: PEP2, CECO, Cuenta, Área, Monto MO"]

        user_action -- "Ver Log (btn-search)" --> open_modal_log["📋 Invocar ItemplanBolsa/getDetalleLogSolBySolicitud"]
        open_modal_log --> render_log["📊 Desplegar modalLogMovimiento: Historial de Transiciones"]

        user_action -- "Atender Solicitud (btn-atender)" --> check_estado_atender{"❓ ¿Estado Solicitud == 1 (PENDIENTE)?"}
        check_estado_atender -- "Sí" --> redirect_atencion["🧭 Redirigir a atencionMasiva?tipoSol=X en Nueva Pestaña"]
        check_estado_atender -- "No" --> alert_no_atendible["⚠️ Botón Oculto / Inhabilitado"]

        user_action -- "Enviar a Quiebre (btn-quiebre)" --> check_estado_quiebre{"❓ ¿Estado Solicitud == 1 (PENDIENTE)?"}
        check_estado_quiebre -- "Sí" --> open_modal_quiebre["📋 Cargar Motivos (flg_tipo = 7) y Abrir modalQuiebre"]
        open_modal_quiebre --> submit_quiebre["👆 Seleccionar Motivo, ingresar Comentario y Confirmar"]
        submit_quiebre --> exec_quiebre["⚙️ Ejecutar POST SolicitudBolsa/enviarQuiebre (Transaccional)"]
        exec_quiebre --> refresh_bandeja["🔄 Refrescar Grilla table-consulta"]
    end

    render_hijos --> end_node(["🔴 Fin: Acción Concluida en Vista"])
    render_log --> end_node
    redirect_atencion --> end_node
    refresh_bandeja --> end_node
    alert_no_atendible --> end_node
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Móvil Telefónica / Integratel
    actor GETEC as Analista GETEC (Finanzas)
    participant UI as Consola Web (/SolicitudOcBolsa/getBandeja)
    participant Core as Backend HubLean (C_consulta_solicitud_oc_bolsa)
    participant LibUtils as Componente lib_utils (RBAC)
    participant ModelSol as SolicitudBolsa_model
    participant ModelPlan as PlanobraBolsa_model
    participant DB as Aurora PostgreSQL (DB)

    Note over Gestor,UI: Fase 1: Acceso, Validación RBAC y Carga Inicial
    Gestor->>UI: 1. Accede a /SolicitudOcBolsa/getBandeja
    UI->>Core: 2. GET /SolicitudOcBolsa/getBandeja
    Core->>Core: 3. Validar sesión activa (usernameSession)
    Core->>LibUtils: 4. getHTMLPermisos(permisos, 451, 452, ID_MODULO_ADMINISTRATIVO)
    LibUtils-->>Core: 5. Retorna hasPermiso = true y menú dinámico
    Core-->>UI: 6. Renderiza vista v_consulta_solicitud_oc_bolsa con filtros
    UI->>Core: 7. GET /SolicitudOcBolsa/getAllEstadoSol
    Core->>ModelSol: 8. getAllEstadoSol()
    ModelSol->>DB: 9. SELECT * FROM estado_solicitud_orden_compra
    DB-->>ModelSol: 10. Listado de estados
    ModelSol-->>Core: 11. Array de estados
    Core-->>UI: 12. Pobla selector #cmbEstado

    Note over Gestor,UI: Fase 2: Consulta Multicriterio ServerSide
    Gestor->>UI: 13. Especifica filtros y pulsa "Consultar" (#btnBuscar)
    UI->>Core: 14. POST /SolicitudOcBolsa/listar (codigo_solicitud, itemplan, idEstado, flg_quiebre=0)
    Core->>ModelSol: 15. getConsultaSolicitudBolsa(filtros, paginación, flg_quiebre=0)
    ModelSol->>DB: 16. Query paginado sobre solicitud_oc_bolsa, planobra_bolsa, empresacolab, contrato
    DB-->>ModelSol: 17. Filas coincidentes + total registros
    ModelSol-->>Core: 18. Dataset estructurado
    Core-->>UI: 19. Renderiza DataTable (#table-consulta) con botones contextuales

    Note over Gestor,UI: Fase 3: Auditoría Jerárquica de Obras Hijas
    Gestor->>UI: 20. Clic en botón "Ver Hijos" (.btn-ver)
    UI->>Core: 21. POST ItemplanBolsa/getDetalleIpHijosByIpBolsa (itemplan_bolsa)
    Core->>ModelPlan: 22. getDetallePoMoByItemplan(itemplan_bolsa)
    ModelPlan->>DB: 23. SELECT de obras hijas, PEP2, CECO, Cuenta, Área y Monto MO
    DB-->>ModelPlan: 24. Registros de hijos
    ModelPlan-->>Core: 25. Array de detalle de obras hijas
    Core-->>UI: 26. Retorna JSON { error: 0, hijos: [...] }
    UI->>UI: 27. Calcula sumatoria total en tfoot y despliega #modalDetalleHijos

    Note over Gestor,UI: Fase 4: Desvío Preventivo a Quiebre Presupuestal
    Gestor->>UI: 28. Clic en botón "Enviar a Quiebre" (.btn-quiebre)
    UI->>Core: 29. GET SolicitudBolsa/getComboMotivoByFiltros (flg_tipo = 7)
    Core->>ModelSol: 30. getAllMotivosByFiltros([7])
    ModelSol->>DB: 31. SELECT * FROM motivo WHERE flg_tipo = 7
    DB-->>ModelSol: 32. Catálogo de motivos de quiebre de bolsa
    ModelSol-->>Core: 33. Lista de motivos
    Core-->>UI: 34. Pobla #cmbMotivo y despliega #modalQuiebre
    Gestor->>UI: 35. Selecciona motivo, ingresa justificación y pulsa "Enviar" (#btnEnviarQuiebre)
    UI->>Core: 36. POST SolicitudBolsa/enviarQuiebre (codigo_solicitud, itemplan_bolsa, idMotivo, comentario)
    Core->>DB: 37. trans_begin()
    Core->>ModelPlan: 38. updatePlanobraBolsa(flg_quiebre = 1, motivo_quiebre_id, comentario_quiebre)
    Core->>ModelSol: 39. updateSolicitudOcBolsa(tipo_movimiento = 4 [ENVIO_QUIEBRE])
    Core->>ModelSol: 40. insertBandejaQuiebreBolsa(datos_quiebre)
    Core->>DB: 41. trans_commit()
    Core-->>UI: 42. Retorna JSON { error: 0, msj: "Se envió a quiebres con éxito." }
    UI->>UI: 43. Cierra modal y refresca grilla table-consulta
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de Filtros y Búsqueda Principal
| Control UI | Identificador DOM / Name | Tipo Funcional | Opciones / Valores Admisibles | Comportamiento y Validación |
|---|---|---|---|---|
| **Código de Solicitud** | `#txtCodigoSolicitud` | Input Texto | Alfanumérico, hasta 14 caracteres | Filtro por el código correlativo unívoco de la solicitud de bolsa (ej: `SOL-BOL-2026-0001`). Opcional. |
| **Itemplan Grupal** | `#txtIpBolsa` | Input Texto | Alfanumérico, hasta 12 caracteres | Filtro por el código identificador del Itemplan Grupal contenedor macro (ej: `26-0110900001`). Opcional. |
| **Estado de Solicitud** | `#cmbEstado` | Select Dropdown (Select2) | Dinámico vía `/SolicitudOcBolsa/getAllEstadoSol` (`1: PENDIENTE`, `2: ATENDIDO`, `3: CANCELADO`, `4: EN QUIEBRE`) | Permite filtrar el estado operativo de las solicitudes de bolsa. Admite opción vacía / Todos. |
| **Botón Consultar** | `#btnBuscar` | Botón Acción | Texto: "Consultar" | Dispara la búsqueda asíncrona, destruye la instancia previa del DataTable `#table-consulta` e inicializa la carga serverSide pasando `flg_quiebre: 0`. Se deshabilita durante la petición. |

### 3.2 Grilla Principal de Consulta (`#table-consulta`) y Acciones por Fila
| Columna en Grilla | Campo de Datos | Tipo / Formato | Comportamiento en Celda y Reglas de Renderizado |
|---|---|---|---|
| **ACCIÓN** | `null` | Contenedor de Botones | Agrupa las acciones disponibles por fila según el estado operativo: |
| • *Log de Movimientos* | `.btn-search` | Botón Icono (`zmdi-search`) | Siempre visible. Abre `#modalLogMovimiento` con la auditoría histórica de la solicitud. |
| • *Ver Hijos* | `.btn-ver` | Botón Icono (`zmdi-eye`) | Siempre visible. Invoca `abrirModalDetalle` y despliega la composición de obras hijas en `#modalDetalleHijos`. |
| • *Atender Solicitud* | `.btn-atender` | Botón Icono (`zmdi-check-circle`) | **Visible exclusivamente si Estado == 1 (PENDIENTE)**. Redirige a `atencionMasiva?tipoSol=${row.tipo_solicitud}` en una nueva pestaña. |
| • *Enviar a Quiebre* | `.btn-quiebre` | Botón Icono (`zmdi-close-circle`) | **Visible exclusivamente si Estado == 1 (PENDIENTE)**. Abre `#modalQuiebre` para tipificar causal y desviar la solicitud a quiebre. |
| **SOLICITUD** | `codigo_solicitud` | Texto | Código correlativo de la solicitud de bolsa generada. |
| **TRANSACCIÓN** | `tipo_sol_desc` | Texto | Modalidad de la solicitud (`CREACIÓN`, `EDICIÓN`, `ANULACIÓN`). |
| **PROVEEDOR** | `proveedor` | Texto | Razón social de la Empresa Colaboradora (EECC) asignada al contrato marco. |
| **CONTRATO MARCO** | `contrato_marco` | Texto | Código del contrato marco contractual vigente asociado al lote. |
| **# IP INDIVIDUALES** | `hijos` / `cantidad_hijos` | Texto Formateado | Formato: `{hijos} de {cantidad_hijos}`, indicando cuántas obras hijas están aprobadas respecto al total registrado en la bolsa. |
| **COSTO TOTAL** | `costo_solicitud` | Numérico Moneda | Sumatoria acumulada del costo cotizado de mano de obra de los Itemplans hijos. Formateado a 3 decimales (`es-PE`). |
| **COSTO SAP** | `costo_sap` | Numérico Moneda | Monto oficial reportado e imputado por SAP ERP tras la atención financiera. Si es nulo, muestra `--`. |
| **FECHA CREACIÓN** | `fecha_creacion` | Fecha y Hora | Timestamp de generación del registro de la solicitud. |
| **GESTOR** | `usuario_registro` | Texto | Nombres y apellidos del gestor de red móvil que emitió la solicitud de bolsa. |
| **USUARIO VALIDADOR** | `usuario_atencion` | Texto | Nombres del analista financiero de GETEC que atendió o liquidó la solicitud. |
| **FECHA VALIDA** | `fecha_atencion` | Fecha y Hora | Timestamp de atención formal de la solicitud en GETEC. |
| **CESTA** | `cesta` | Texto | Código correlativo de Cesta presupuestaria emitida en SAP ERP. |
| **ORDEN DE COMPRA** | `orden_compra` | Texto Resaltado | Número oficial de la Orden de Compra SAP. Resaltado en color rojo y negrita si existe; `--` si está pendiente. |
| **ITEMPLAN GRUPAL** | `itemplan_bolsa` | Texto | Código identificador del Itemplan Contenedor macro de la bolsa. |
| **ESTADO** | `estado_solicitud` | Texto / Badge | Estado operativo de la solicitud (`PENDIENTE`, `ATENDIDO`, `CANCELADO`, `EN QUIEBRE`). |
| **TIPO PRESUPUESTO** | `tipo_presupuesto` | Texto | Tipología de imputación financiera de la bolsa (`CAPEX` o `OPEX`). |

### 3.3 Modales Operativos Especializados

#### Modal 1: Detalle de Hijos de Itemplan Grupal (`#modalDetalleHijos`)
Desplegado al pulsar `.btn-ver`. Muestra la composición financiera desagregada de todas las obras hijas vinculadas:
* **Tabla de Detalle (`#table-hijos`):**
  * `ITEMPLAN`: Código individual de la obra hija (ej: `26-0110900015`).
  * `PEP2`: Elemento PEP nivel 2 asignado para imputación contable.
  * `CECO`: Centro de Costos financiero imputado.
  * `CUENTA`: Cuenta mayor contable imputada.
  * `ÁREA FUNCIONAL`: Área funcional asociada a la línea de gasto.
  * `LÍNEA OPEX`: Denominación de la línea presupuestaria operativa (si aplica).
  * `MONTO`: Costo de Mano de Obra de la obra hija, formateado a 3 decimales.
* **Fila de Totales (`tfoot`):** Columna consolidada en color amarillo que calcula en tiempo real la sumatoria de montos de todos los hijos en estado activo (excluyendo cancelados `idEstadoPlan != 6`).
* **Resaltado de Obras Canceladas:** Si una obra hija posee `idEstadoPlan == 6`, la fila se colorea en tono rojizo de advertencia.

#### Modal 2: Log de Movimientos de Solicitud Grupal (`#modalLogMovimiento`)
Desplegado al pulsar `.btn-search`. Permite auditar la cadena histórica de transiciones:
* **Tabla de Historial (`#table-log-movimiento`):**
  * `ESTADO ANTERIOR`: Estado previo de la solicitud (o `INICIO` si es creación). Si el movimiento es de quiebre (`tipo_movimiento IN (4,5)`), se agrupa con texto explicativo `"Situación Quiebres"`.
  * `ESTADO NUEVO`: Estado promovido tras la acción.
  * `TIPO MOVIMIENTO`: Descripción de la operación realizada.
  * `COMENTARIO`: Texto libre ingresado por el operador o sistema al mutar el estado.
  * `USUARIO REGISTRO`: Usuario que ejecutó la transición.
  * `FECHA REGISTRO`: Timestamp exacto del cambio.
  * `FECHA INI. ATEN. ANTERIOR`: Timestamp previo de inicio de atención.
  * `FECHA INI. ATEN. NUEVO`: Nuevo timestamp de inicio de atención en GETEC.

#### Modal 3: Enviar a Quiebre Solicitud Grupal (`#modalQuiebre`)
Desplegado al pulsar `.btn-quiebre` sobre solicitudes en estado `PENDIENTE`:
* **Selector de Motivo (`#cmbMotivo`):** Select2 cargado asíncronamente desde `SolicitudBolsa/getComboMotivoByFiltros` filtrando motivos de bolsa (`flg_tipo = 7`). Obligatorio.
* **Comentario de Justificación (`#txtComentarioQuiebre`):** Textarea de 5 líneas para registrar la justificación del desvío financiero. Limpia automáticamente saltos de línea y espacios redundantes en cliente. Obligatorio.
* **Botón Confirmar (`#btnEnviarQuiebre`):** Dispara diálogo SweetAlert de confirmación ("¿Está seguro de enviar la solicitud a quiebre?"). Al confirmar, ejecuta `/SolicitudBolsa/enviarQuiebre` de manera transaccional.

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Expiración de sesión de usuario autenticado | `MSG-MAS-OCG-001` | `$logedUser == null` / `redirect('login')` | SEGURIDAD / RBAC | Redirección inmediata a login | "Su sesión ha expirado, ingrese nuevamente." |
| Usuario sin permiso DB 452 (Bandeja Grupal) | `MSG-MAS-OCG-002` | `empty($result['hasPermiso'])` en `C_consulta` | SEGURIDAD / RBAC | Bloqueo de acceso y redirección a login | "Acceso denegado: no cuenta con privilegios para la Bandeja de Orden de Compra Grupal." |
| Código de Solicitud no proporcionado en acción | `MSG-MAS-OCG-005` | `empty($codigoSolicitud)` | GESTOR MOVIL TELEFONICA | Bloqueo de apertura de modales y notificación de error | "Solicitud Grupal inválido." |
| Itemplan Grupal no proporcionado o inválido | `MSG-MAS-OCG-006` | `empty($itemplanBolsa)` | GESTOR MOVIL TELEFONICA | Bloqueo de consulta de hijos y notificación | "Itemplan Grupal inválido." |
| Omisión de motivo al enviar a quiebre | `MSG-MAS-OCG-007` | `empty($idMotivo)` | GESTOR MOVIL TELEFONICA | Bloqueo de envío y mensaje de validación | "Motivo inválido." |
| Omisión de comentario al enviar a quiebre | `MSG-MAS-OCG-008` | `empty($comentario)` | GESTOR MOVIL TELEFONICA | Bloqueo de envío y mensaje de validación | "Comentario inválido." |
| Estado de Itemplan no apto para quiebre | `MSG-MAS-OCG-009` | `in_array($estado, [CANCELADO, TERMINADO])` | GESTOR MOVIL TELEFONICA | Rechazo transaccional de la operación | "Estado de Itemplan Grupal inválido." |
| Falla al cargar desglose de Itemplans hijos | `MSG-MAS-OCG-010` | `empty($infoIpBolsa)` | GESTOR MOVIL TELEFONICA | Cierre de carga y notificación de fallo | "Hubo un error al traer la información del Ip Grupal." |
| Falla al recuperar log de movimientos | `MSG-MAS-OCG-011` | `data.error != 0` en `getDetalleLogSol` | SISTEMA / HUBLEAN | Cierre de carga y notificación SweetAlert | "Error en la consulta de historial de movimientos." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-010` (Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX):** La bolsa grupal define desde su creación si opera bajo régimen presupuestario CAPEX (imputación a PEP 1 y PEP 2 con producto estándar `5000045046` en `config_id_producto_capex`) o régimen OPEX (imputación a CECO, Cuenta y Área Funcional con derivación de producto desde `cuenta_x_producto`). Dicha naturaleza condiciona las columnas visualizadas en el detalle de hijos.
* **`RN-MAS-011` (Asociación Jerárquica Condicional a Itemplan Grupal / OC Grupal):** Los Itemplans hijos vinculados a la bolsa deben pertenecer a la misma Empresa Colaboradora, Contrato Marco y tipología presupuestaria que el Itemplan Contenedor activo.
* **`RN-MAS-013` (Agrupación y Reglas de Presupuesto en OC Bolsa Móvil):** La OC Bolsa agrupa múltiples obras bajo un único techo presupuestal y cesta ante SAP ERP, administrando el consumo financiero consolidado.
* **`RN-MAS-020` (Transición de Estado Condicional de Itemplan Bolsa al Registrar Cotización de Itemplan Hijo):** Cuando el primer Itemplan hijo registra exitosamente su cotización de Mano de Obra, el contenedor `Itemplan Bolsa` transiciona de forma automática de `REGISTRADO` a `EN APROBACIÓN`.
* **`RN-MAS-021` (Fast-Track y Asignación Directa de OC Bolsa / Itemplan Hijo en Aprobación de Cotización):** Al aprobarse la cotización de una obra hija asociada a una bolsa cuya orden de compra ya fue atendida por GETEC en SAP, la obra hija hereda de forma automática el número de OC y Cesta de la bolsa y transiciona de forma directa a **`EN OBRA`** (bypass de la fase `PDT. OC`).
* **`RN-MAS-022` (Validación de Disponibilidad Presupuestal, Costo Mínimo y Vigencia de Contrato Marco):** Para conformar y consultar la bolsa, el contrato marco de la contrata debe encontrarse activo y la suma consolidada de costos de los hijos no debe exceder el presupuesto disponible del elemento PEP o de la línea OPEX.
* **`RN-GLO-001` (Secuencia Obligatoria de Estados del Itemplan):** El ciclo de vida de los Itemplans hijos y del contenedor macro de bolsa respeta la secuencia canónica de transiciones, registrando auditoría delta inmutable en `log_solicitud_oc_bolsa`, `log_planobra_bolsa` y `log_bandeja_quiebres_bolsa` con timestamp y usuario ejecutor.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo RBAC/JWT):** Toda consulta y operación sobre las solicitudes de bolsa requiere credenciales de sesión activas y el permiso `452` asignado a roles autorizados de Más Despliegue (`GESTOR MOVIL TELEFONICA`, `ADMINISTRADOR`, `GESTOR PRESUPUESTAL`).

---

## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Monitoreo Multicriterio de Solicitudes de Bolsa Activas
* **Propósito Operativo:** Permitir al gestor de red móvil y al analista de GETEC consultar, filtrar y monitorear el universo de solicitudes de órdenes de compra grupales regulares (`flg_quiebre = 0`).
* **Criterios de Entrada (Filtros):** `codigo_solicitud` (alfanumérico, máx 14), `itemplan` (alfanumérico, máx 12), `idEstado` (dropdown de estados de solicitud).
* **Lógica de Decisión y Reglas de Negocio:**
  * Validar sesión activa y verificar posesión del Permiso DB ID `452` (`MSG-MAS-OCG-002`).
  * Ejecutar consulta paginada serverSide sobre `solicitud_oc_bolsa` enlazando con `planobra_bolsa`, `empresacolab`, `contrato_padre` y `estado_solicitud_orden_compra`.
  * Formatear importes monetarios a 3 decimales (`es-PE`) y calcular la relación de obras aprobadas vs. cantidad total de hijos.
  * Habilitar condicionalmente los botones de acción: "Atender Solicitud" y "Enviar a Quiebre" únicamente cuando el estado de la solicitud sea estrictamente `1` (`PENDIENTE`).
* **Resultado y Efecto de Negocio:** Despliegue de la grilla de solicitudes grupales con paginación y acciones contextuales por fila.
* 📌 *Traza Legacy de Verificación:* `/SolicitudOcBolsa/getBandeja` y `/SolicitudOcBolsa/listar` en `C_consulta_solicitud_oc_bolsa.php`.

#### Capacidad 2: Auditoría Jerárquica y Desglose Financiero de Itemplans Hijos
* **Propósito Operativo:** Inspeccionar en ventana modal la composición detallada de todas las obras individuales que conforman la bolsa presupuestaria seleccionada.
* **Criterios de Entrada:** `itemplan_bolsa` (código de Itemplan Grupal) y `tipo_solicitud` (entero).
* **Lógica de Decisión y Reglas de Negocio:**
  * Validar que el identificador del Itemplan Grupal sea válido (`MSG-MAS-OCG-006`).
  * Recuperar de la base de datos la lista de obras hijas asociadas a través de `planobra_bolsa_x_solicitud_oc` y `planobra`.
  * Extraer por cada obra hija: código de Itemplan, PEP 2, CECO, Cuenta, Área Funcional, Línea OPEX y costo de Mano de Obra (`monto_mo`).
  * Calcular dinámicamente en el cliente la sumatoria total del monto de mano de obra de las obras activas, excluyendo aquellas en estado cancelado (`idEstadoPlan != 6`).
  * Aplicar estilo visual de advertencia (fondo rojizo) a las obras hijas canceladas.
* **Resultado y Efecto de Negocio:** Despliegue del modal `#modalDetalleHijos` con la estructura financiera completa y el total consolidado de la bolsa.
* 📌 *Traza Legacy de Verificación:* `ItemplanBolsa/getDetalleIpHijosByIpBolsa` en `C_consulta_solicitud_oc_bolsa.php`.

#### Capacidad 3: Trazabilidad y Log de Movimientos Históricos de la Solicitud
* **Propósito Operativo:** Proporcionar auditoría completa sobre el historial de transiciones de estado, operaciones y comentarios registrados para una solicitud grupal específica.
* **Criterios de Entrada:** `codigoSolicitud` (código alfanumérico de la solicitud).
* **Lógica de Decisión y Reglas de Negocio:**
  * Validar que el código de solicitud no sea nulo ni vacío (`MSG-MAS-OCG-005`).
  * Consultar la tabla `log_solicitud_oc_bolsa` ordenando cronológicamente de forma ascendente por timestamp de registro.
  * Formatear visualmente transiciones especiales: si el movimiento corresponde a quiebre (`tipo_movimiento IN (4,5)`), combinar celdas con etiqueta central `"Situación Quiebres"`.
* **Resultado y Efecto de Negocio:** Despliegue del modal `#modalLogMovimiento` con el historial inmutable de auditoría.
* 📌 *Traza Legacy de Verificación:* `ItemplanBolsa/getDetalleLogSolBySolicitud` en `C_consulta_solicitud_oc_bolsa.php`.

#### Capacidad 4: Desvío Preventivo y Envío de Solicitud de Bolsa a Quiebre
* **Propósito Operativo:** Permitir al gestor desviar una solicitud grupal en estado `PENDIENTE` hacia la bandeja de quiebres por insuficiencia presupuestal o reparos administrativos.
* **Criterios de Entrada:** `codigo_solicitud`, `itemplan_bolsa`, `idMotivo` (entero de catálogo), `comentario` (texto libre).
* **Lógica de Decisión y Reglas de Negocio:**
  * Validar que la solicitud se encuentre estrictamente en estado `1` (`PENDIENTE`).
  * Poblar el selector de motivos consultando `motivo` con filtro `flg_tipo = 7` (motivos de quiebre de bolsa).
  * Validar que el usuario haya seleccionado un motivo (`MSG-MAS-OCG-007`) e ingresado un comentario (`MSG-MAS-OCG-008`).
  * Sanitizar el comentario eliminando saltos de línea y dobles espacios.
  * Ejecutar transacción atómica:
     1. Actualizar `planobra_bolsa` fijando `flg_quiebre = 1`, `fecha_quiebre = NOW()`, `comentario_quiebre = comentario`, `motivo_quiebre_id = idMotivo` y registrar en `log_planobra_bolsa`.
     2. Actualizar `solicitud_oc_bolsa` registrando evento en `log_solicitud_oc_bolsa` con `tipo_movimiento = 4` (`ENVIO_QUIEBRE`).
     3. Insertar registro en `log_bandeja_quiebres_bolsa`.
* **Resultado y Efecto de Negocio:** La solicitud desaparece de la bandeja regular y pasa a estar disponible en la Bandeja de Quiebres Grupales (`/SolicitudOcBolsa/getBandejaQuiebre`).
* 📌 *Traza Legacy de Verificación:* `SolicitudBolsa/enviarQuiebre` en `C_consulta_solicitud_oc_bolsa.php`.

### 6.2 Criterios de Aceptación para Historias de Usuario (INVEST / BDD)

* **Escenario 1: Consulta Conforme de Bandeja de Solicitudes Grupales (Happy Path):**
  * **Dado que** un Gestor Móvil Telefónica cuenta con sesión activa y permiso RBAC `452`,
  * **Cuando** accede a `/SolicitudOcBolsa/getBandeja` y pulsa "Consultar",
  * **Entonces** el sistema consulta y despliega en `#table-consulta` el listado de solicitudes regulares (`flg_quiebre = 0`), mostrando para cada fila los botones de Log y Ver Hijos, y habilitando condicionalmente "Atender" y "Enviar a Quiebre" únicamente si el estado es `PENDIENTE`.

* **Escenario 2: Visualización de Desglose de Obras Hijas con Sumatoria Automática:**
  * **Dado que** el gestor visualiza una solicitud de bolsa en la grilla principal,
  * **Cuando** hace clic en el botón "Ver Hijos" (`.btn-ver`),
  * **Entonces** el sistema abre el modal `#modalDetalleHijos`, lista las obras hijas con sus elementos PEP2, CECO, Cuenta, Área y Línea OPEX, y calcula en el pie de tabla la sumatoria exacta del costo de Mano de Obra de las obras no canceladas.

* **Escenario 3: Desvío Exitoso de Solicitud de Bolsa a Quiebre Presupuestal:**
  * **Dado que** una solicitud de bolsa se encuentra en estado `PENDIENTE`,
  * **Cuando** el gestor pulsa "Enviar a Quiebre" (`.btn-quiebre`), selecciona un motivo válido de catálogo, ingresa un comentario justificativo y confirma la operación,
  * **Entonces** el sistema ejecuta `enviarQuiebre` de forma transaccional, actualiza `flg_quiebre = 1` en `planobra_bolsa`, inserta la auditoría en `log_bandeja_quiebres_bolsa` y `log_solicitud_oc_bolsa`, cierra el modal y retira la solicitud de la grilla de consulta regular.

* **Escenario 4: Bloqueo de Acceso por Ausencia de Permiso DB 452:**
  * **Dado que** un usuario autenticado carece del permiso DB `452`,
  * **Cuando** intenta acceder a `/SolicitudOcBolsa/getBandeja`,
  * **Entonces** el sistema bloquea el acceso y lo redirige a la pantalla de login (`MSG-MAS-OCG-002`).

### 6.3 Matriz de Trazabilidad a Historias de Usuario (INVEST)

| Subflujo / Capacidad Origen | Código de Historia | Título Oficial de la Historia | Bounded Context | Tipo de Historia | Entregable / Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Capacidad 1: Consulta y Monitoreo Multicriterio de Bandeja** | `HU-MAS-088` | Consola de Consulta y Monitoreo Multicriterio de Solicitudes de Orden de Compra Grupal | `mas_despliegue` | Frontend / Operativo / Paginación | `04_borradores/HU-MAS-088/` (`Draft`) |
| **Capacidad 2: Auditoría Jerárquica y Desglose Financiero de Obras Hijas** | `HU-MAS-089` | Auditoría Jerárquica y Desglose Financiero de Obras Hijas en Solicitudes de Bolsa | `mas_despliegue` | Frontend / Modal / Auditoría Financiera | `04_borradores/HU-MAS-089/` (`Draft`) |
| **Capacidad 3: Trazabilidad y Log de Movimientos Históricos** | `HU-MAS-090` | Inspección Histórica y Trazabilidad Cronológica de Movimientos de Solicitud de Bolsa | `mas_despliegue` | Frontend / Modal / Trazabilidad Histórica | `04_borradores/HU-MAS-090/` (`Draft`) |
| **Capacidad 4: Desvío Preventivo y Envío de Solicitud de Bolsa a Quiebre** | `HU-MAS-091` | Desvío Preventivo y Retención por Quiebre Presupuestal de Solicitud de Bolsa | `mas_despliegue` | Frontend / Transaccional / Gestión Quiebres | `04_borradores/HU-MAS-091/` (`Draft`) |

