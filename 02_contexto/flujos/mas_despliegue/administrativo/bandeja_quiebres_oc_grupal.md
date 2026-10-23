---
flow_id: "FLUJO-MAS-ADM-QUIEBRE-OC-GRUPAL"
name: "Flujo Administrativo: Bandeja de Quiebres de Orden de Compra Grupal (/SolicitudOcBolsa/getBandejaQuiebre)"
domain: "mas_despliegue"
subdomain: "administrativo"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-134"
  child_stories:
    - "HU-MAS-092"
    - "HU-MAS-093"
    - "HU-MAS-094"
  antecessor_stories:
    - "HU-MAS-091"
  successor_stories:
    - "HU-MAS-085"
    - "HU-MAS-086"
legacy_trace:
  route: "SolicitudOcBolsa/getBandejaQuiebre"
  permission_db_id: 453
  controller: "controllers/cf_solicitud_oc_bolsa/C_bandeja_quiebre_oc_bolsa.php"
  view: "views/vf_solicitud_oc_bolsa/v_bandeja_quiebre_oc_bolsa.php"
  module_js:
    - "https://cdnjs.cloudflare.com/ajax/libs/axios/1.6.8/axios.min.js"
    - "public/jquery.numeric/jquery.numeric-min.js"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-011"
  - "RN-MAS-022"
  - "RN-MAS-024"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo Administrativo: Bandeja de Quiebres de Orden de Compra Grupal (`/SolicitudOcBolsa/getBandejaQuiebre`)

> **Identificador:** `FLUJO-MAS-ADM-QUIEBRE-OC-GRUPAL`  
> **Propósito Operativo:** Consola centralizada de gestión financiera y resolución de contingencias presupuestales para solicitudes de Órdenes de Compra en modalidad Grupal / Bolsa de Compras que han sido desviadas a quiebre presupuestal (`flg_quiebre = 1`). Permite al equipo de GETEC auditar las causales de quiebre, inspeccionar la composición de obras hijas asociadas, evaluar la suficiencia presupuestal y dictaminar la liberación transaccional de la bolsa hacia el circuito regular de atención ante SAP ERP.  
> **Ruta Legacy de Acceso:** `/SolicitudOcBolsa/getBandejaQuiebre` (Permiso DB: `453` - *Bandeja Quiebres Oc Grupal*, Módulo Padre DB: `451` - *Orden De Compra IP Grupal*)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Administrativo / Certificación y Compras  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Gobernar la inspección técnica, auditoría económica y dictamen resolutivo de todas las solicitudes de Orden de Compra en modalidad de **Bolsa de Compras (Itemplan Grupal)** retenidas en **quiebre presupuestal o administrativo** (`flg_quiebre = 1`) en Más Despliegue (`Plan Obra 2.1 / HubLean`).

El módulo provee al equipo de **GETEC (Gestión Económica / Finanzas)** las capacidades operativas para:
1. **Consulta Especializada de Solicitudes en Quiebre (`/SolicitudOcBolsa/listar` con `flg_quiebre = 1`):** Filtrar y visualizar el universo de bolsas retenidas, identificando de manera explícita el Motivo de Quiebre (`motivo_quiebre_desc`), Comentario Justificativo, Fecha del Desvío a Quiebre y Usuario que derivó la solicitud.
2. **Auditoría Financiera de Obras Hijas (`ItemplanBolsa/getDetalleIpHijosByIpBolsa`):** Inspeccionar el desglose de todas las obras hijas vinculadas a la bolsa en quiebre, verificando si el motivo se origina en falta de cupo de elementos PEP 2 (CAPEX) o insuficiencia en la combinatoria de CECO/Cuenta/Línea OPEX (OPEX).
3. **Trazabilidad y Log de Situación de Quiebre (`ItemplanBolsa/getDetalleLogSolBySolicitud`):** Auditar el histórico de transiciones en `log_solicitud_oc_bolsa` y los registros dedicados en `log_bandeja_quiebres_bolsa`.
4. **Liberación Transaccional de Quiebre (`/SolicitudOcBolsa/liberarQuiebre`):** Dictaminar favorablemente la regularización presupuestaria mediante confirmación interactiva, restituyendo atómicamente la solicitud al estado `1` (`PENDIENTE`), retirando la condición `flg_quiebre = 0` en `planobra_bolsa` y reincorporándola a la cola de Atención Masiva de SAP.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Analista GETEC (Finanzas) | Gestor Móvil Telefónica (`idPerfil IN [57, 4, 53]`) | HubLean (Sistema Orquestador) | SAP ERP (Sistema Financiero) |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso y Validación de Privilegios RBAC (453)** | **A / R** | C | **S** (Valida Permiso DB 453) | - |
| **2. Consulta de Solicitudes en Quiebre** | **A / R** | I | **R** (Query Paginado con flg_quiebre = 1) | - |
| **3. Inspección Causa Raíz y Detalle de Hijos** | **A / R** | C | **R** (Recupera Desglose Financiero) | - |
| **4. Dictamen y Liberación de Quiebre** | **A / R** | I | **R** (Ejecuta Transacción de Liberación) | - |
| **5. Auditoría en log_bandeja_quiebres_bolsa** | I | I | **R** (Inserta Trazabilidad Inmutable) | - |
| **6. Reincorporación a Cola de Atención Regular** | **A / R** | I | **R** (Transita a PENDIENTE / flg_quiebre=0) | I |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Control de Acceso RBAC"]
        start_node(["🟢 Inicio: Acceso a /SolicitudOcBolsa/getBandejaQuiebre"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> check_permiso{"❓ ¿Cuenta con Permiso DB ID 453?"}
        check_permiso -- "No" --> redirect_denied["🔴 Bloquear Acceso / Redirigir a Login"]
        check_permiso -- "Sí" --> render_view["📋 Renderizar Vista: v_bandeja_quiebre_oc_bolsa"]
    end

    subgraph S2 ["2. Carga y Filtrado de Solicitudes en Quiebre"]
        render_view --> apply_filters["👆 Configurar Filtros (txtCodigoSolicitud, txtIpBolsa, cmbEstado)"]
        apply_filters --> click_search["👆 Clic en Consultar (btnBuscar)"]
        click_search --> fetch_quiebres["⚙️ Invocar POST /SolicitudOcBolsa/listar (flg_quiebre = 1)"]
        fetch_quiebres --> render_table["📊 Renderizar Grilla con Motivos de Quiebre"]
    end

    subgraph S3 ["3. Auditoría de Causa y Liberación Transaccional"]
        render_table --> select_row_action{"❓ ¿Acción Seleccionada en Fila?"}

        select_row_action -- "Ver Hijos (btn-ver)" --> open_modal_hijos["📋 Invocar ItemplanBolsa/getDetalleIpHijosByIpBolsa"]
        open_modal_hijos --> render_hijos["📊 Desplegar Detalle de Hijos y Techos Presupuestales"]

        select_row_action -- "Ver Log (btn-search)" --> open_modal_log["📋 Invocar ItemplanBolsa/getDetalleLogSolBySolicitud"]
        open_modal_log --> render_log["📊 Desplegar Auditoría de Transiciones y Quiebres"]

        select_row_action -- "Liberar Quiebre (btn-liberar)" --> prompt_confirm{"❓ ¿Confirmar Liberación de Quiebre?"}
        prompt_confirm -- "No" --> cancel_action["⚪ Cancelar Operación"]
        prompt_confirm -- "Sí" --> exec_liberar["⚙️ Ejecutar POST /SolicitudOcBolsa/liberarQuiebre (Transaccional)"]
        exec_liberar --> notify_success["✅ Notificación: Solicitud liberada exitosamente"]
        notify_success --> refresh_grilla["🔄 Recargar Grilla de Quiebres"]
    end

    render_hijos --> end_node(["🔴 Fin: Acción Concluida en Vista"])
    render_log --> end_node
    cancel_action --> end_node
    refresh_grilla --> end_node
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor GETEC as Analista GETEC (Finanzas)
    participant UI as Consola Web (/SolicitudOcBolsa/getBandejaQuiebre)
    participant Core as Backend HubLean (C_bandeja_quiebre_oc_bolsa)
    participant LibUtils as Componente lib_utils (RBAC)
    participant ModelSol as SolicitudBolsa_model
    participant ModelPlan as PlanobraBolsa_model
    participant DB as Aurora PostgreSQL (DB)

    Note over GETEC,UI: Fase 1: Acceso y Validación de Privilegios RBAC (453)
    GETEC->>UI: 1. Accede a /SolicitudOcBolsa/getBandejaQuiebre
    UI->>Core: 2. GET /SolicitudOcBolsa/getBandejaQuiebre
    Core->>Core: 3. Validar sesión activa (usernameSession)
    Core->>LibUtils: 4. getHTMLPermisos(permisos, 451, 453, ID_MODULO_ADMINISTRATIVO)
    LibUtils-->>Core: 5. Retorna hasPermiso = true y menú dinámico
    Core-->>UI: 6. Renderiza vista v_bandeja_quiebre_oc_bolsa

    Note over GETEC,UI: Fase 2: Consulta ServerSide de Solicitudes en Quiebre
    GETEC->>UI: 7. Aplica filtros y pulsa "Consultar" (#btnBuscar)
    UI->>Core: 8. POST /SolicitudOcBolsa/listar (codigo_solicitud, itemplan, flg_quiebre=1)
    Core->>ModelSol: 9. getConsultaSolicitudBolsa(filtros, flg_quiebre=1)
    ModelSol->>DB: 10. SELECT sobre solicitud_oc_bolsa INNER JOIN planobra_bolsa WHERE pb.flg_quiebre = 1
    DB-->>ModelSol: 11. Solicitudes en quiebre + motivos y comentarios
    ModelSol-->>Core: 12. Dataset con columnas de quiebre
    Core-->>UI: 13. Renderiza grilla (#table-consulta) mostrando botón "Liberar" (.btn-liberar)

    Note over GETEC,UI: Fase 3: Liberación Transaccional de la Solicitud
    GETEC->>UI: 14. Clic en botón "Liberar Solicitud" (.btn-liberar)
    UI->>UI: 15. Diálogo SweetAlert: "¿Está seguro de liberar la solicitud?"
    GETEC->>UI: 16. Confirma liberación
    UI->>Core: 17. POST /SolicitudOcBolsa/liberarQuiebre (codigo_solicitud, itemplan_bolsa)
    Core->>DB: 18. trans_begin()
    Core->>ModelPlan: 19. updatePlanobraBolsa(flg_quiebre = 0, comentario_log = "Liberación de Quiebre")
    Core->>ModelSol: 20. updateSolicitudOcBolsa(estado = 1 [PENDIENTE], tipo_movimiento = 5 [LIBERACION_QUIEBRE])
    Core->>ModelSol: 21. insertBandejaQuiebreBolsa(codigo_solicitud, itemplan_bolsa, idUsuario, flg_accion = 2)
    Core->>DB: 22. trans_commit()
    Core-->>UI: 23. Retorna JSON { error: 0, msj: "La solicitud ha sido liberada exitosamente." }
    UI->>UI: 24. Muestra notificación de éxito y recarga DataTable de quiebres
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de Filtros y Búsqueda en Bandeja de Quiebres
| Control UI | Identificador DOM / Name | Tipo Funcional | Opciones / Valores Admisibles | Comportamiento y Validación |
|---|---|---|---|---|
| **Código de Solicitud** | `#txtCodigoSolicitud` | Input Texto | Alfanumérico, hasta 14 caracteres | Filtro por el código correlativo de la solicitud en quiebre. Opcional. |
| **Itemplan Grupal** | `#txtIpBolsa` | Input Texto | Alfanumérico, hasta 12 caracteres | Filtro por el código identificador del Itemplan Grupal contenedor retenido. Opcional. |
| **Estado de Solicitud** | `#cmbEstado` | Select Dropdown (Select2) | Dinámico vía `/SolicitudOcBolsa/getAllEstadoSol` | Filtro por estado de solicitud. Por defecto filtra solicitudes con quiebre activo. |
| **Botón Consultar** | `#btnBuscar` | Botón Acción | Texto: "Consultar" | Dispara la búsqueda serverSide forzando el parámetro `flg_quiebre: 1`. |

### 3.2 Grilla de Solicitudes en Quiebre y Acciones por Fila
| Columna en Grilla | Campo de Datos | Tipo / Formato | Comportamiento en Celda y Reglas de Renderizado |
|---|---|---|---|
| **ACCIÓN** | `null` | Contenedor de Botones | Agrupa las acciones resolutivas y de inspección por fila: |
| • *Liberar Solicitud* | `.btn-liberar` | Botón Icono (`zmdi-assignment-return`) | **Color verde.** Solicita confirmación SweetAlert ("¿Está seguro de liberar la solicitud?"). Al aceptar, invoca `/SolicitudOcBolsa/liberarQuiebre`. |
| • *Ver Hijos* | `.btn-ver` | Botón Icono (`zmdi-eye`) | Abre `#modalDetalleHijos` mostrando el desglose financiero de obras hijas subordinadas. |
| • *Log de Movimientos* | `.btn-search` | Botón Icono (`zmdi-search`) | Abre `#modalLogMovimiento` mostrando la trazabilidad del desvío a quiebre. |
| **SOLICITUD** | `codigo_solicitud` | Texto | Código unívoco de la solicitud de bolsa retenida. |
| **ITEMPLAN GRUPAL** | `itemplan_bolsa` | Texto | Código identificador del Itemplan Contenedor macro. |
| **MOTIVO QUIEBRE** | `motivo_quiebre_desc` | Texto Resaltado | Causal tipificada del desvío (catálogo `motivo` con `flg_tipo = 7`, ej: *Falta de Presupuesto PEP / Sin Saldo*). |
| **COMENTARIO QUIEBRE**| `comentario_quiebre` | Texto | Justificación técnica ingresada por el gestor al enviar la bolsa a quiebre. |
| **FECHA QUIEBRE** | `fecha_quiebre` | Fecha y Hora | Timestamp en que la bolsa fue derivada a quiebre presupuestal. |
| **PROVEEDOR** | `proveedor` | Texto | Razón social de la Empresa Colaboradora asignada al contrato. |
| **CONTRATO MARCO** | `contrato_marco` | Texto | Código del contrato marco contractual vigente asociado al lote. |
| **# IP INDIVIDUALES** | `hijos` / `cantidad_hijos` | Texto Formateado | Formato: `{hijos} de {cantidad_hijos}`. |
| **COSTO TOTAL** | `costo_solicitud` | Numérico Moneda | Costo cotizado acumulado de Mano de Obra en soles (`es-PE`, 3 decimales). |
| **ESTADO** | `estado_solicitud` | Badge Rojo | Muestra el estado operativo de la solicitud (`EN QUIEBRE` / `PENDIENTE`). |
| **TIPO PRESUPUESTO** | `tipo_presupuesto` | Texto | Imputación financiera de la bolsa (`CAPEX` o `OPEX`). |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Expiración de sesión de usuario autenticado | `MSG-MAS-OCG-001` | `$logedUser == null` / `redirect('login')` | SEGURIDAD / RBAC | Redirección inmediata a login | "Su sesión ha expirado, ingrese nuevamente." |
| Usuario sin permiso DB 453 (Quiebres Grupal) | `MSG-MAS-OCG-003` | `empty($result['hasPermiso'])` en `C_bandeja_quiebre` | SEGURIDAD / RBAC | Bloqueo de acceso y redirección a login | "Acceso denegado: no cuenta con privilegios para la Bandeja de Quiebres de OC Grupal." |
| Código de Solicitud no proporcionado | `MSG-MAS-OCG-005` | `empty($codigoSolicitud)` | GESTIÓN GETEC | Bloqueo de liberación y mensaje de alerta | "Solicitud Grupal inválido." |
| Itemplan Grupal no proporcionado o inválido | `MSG-MAS-OCG-006` | `empty($itemplanBolsa)` | GESTIÓN GETEC | Bloqueo de operación y notificación | "Itemplan Grupal inválido." |
| Estado de Itemplan no apto para liberación | `MSG-MAS-OCG-009` | `in_array($estado, [CANCELADO, TERMINADO])` | GESTIÓN GETEC | Rechazo transaccional de la operación | "Estado de Itemplan Grupal inválido." |
| Falla al recuperar información de la solicitud | `MSG-MAS-OCG-013` | `empty($infoSolicitudBolsa)` | GESTIÓN GETEC | Interrupción del proceso transaccional | "Hubo un error al traer la información de la Solicitud Grupal." |
| Falla al recuperar información del Itemplan | `MSG-MAS-OCG-010` | `empty($infoIpBolsa)` | GESTIÓN GETEC | Interrupción del proceso transaccional | "Hubo un error al traer la información del Ip Grupal." |
| Liberación exitosa de solicitud en quiebre | `MSG-MAS-OCG-012` | `data.error == 0` en `liberarQuiebre` | GESTIÓN GETEC | Notificación de éxito y recarga de grilla | "La solicitud ha sido liberada exitosamente." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-010` (Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX):** El tratamiento del quiebre presupuestal evalúa la naturaleza financiera de la bolsa: en bolsas CAPEX se requiere regularizar saldo en PEP 1 y PEP 2 (producto `5000045046` en `config_id_producto_capex`); en bolsas OPEX se evalúa disponibilidad en CECO/Cuenta/Área Funcional (vía `cuenta_x_producto`).
* **`RN-MAS-011` (Asociación Jerárquica Condicional a Itemplan Grupal / OC Grupal):** La retención en quiebre congela la tramitación de todas las obras hijas vinculadas a la bolsa, impidiendo que transicionen a la fase de construcción hasta que la bolsa sea liberada y atendida por GETEC.
* **`RN-MAS-022` (Validación de Disponibilidad Presupuestal, Costo Mínimo y Vigencia de Contrato Marco):** Para dictaminar la liberación de un quiebre por falta de fondos, GETEC debe validar que la cuenta o elemento PEP cuente con disponibilidad suficiente para cubrir la sumatoria del costo total cotizado.
* **`RN-MAS-024` (Unicidad de Orden de Compra y Control de Quiebres Presupuestales en Carga Masiva):** Ninguna solicitud en quiebre activo (`flg_quiebre = 1`) puede ser procesada en la Atención Masiva de SAP; la liberación formal en esta bandeja es prerrequisito obligatorio para su atención.
* **`RN-GLO-001` (Secuencia Obligatoria de Estados del Itemplan):** La liberación del quiebre revierte `flg_quiebre` a `0`, restaura la solicitud a estado `1` (`PENDIENTE`) y persiste auditoría inmutable en `log_bandeja_quiebres_bolsa` y `log_solicitud_oc_bolsa` registrando usuario de GETEC y timestamp.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo RBAC/JWT):** El acceso a la Bandeja de Quiebres y la ejecución de liberaciones exige sesión activa y la posesión formal del Permiso DB ID `453` asignado a perfiles autorizados de GETEC y administración presupuestal.

---

## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Filtrado de Solicitudes de Bolsa en Quiebre Presupuestal
* **Propósito Operativo:** Permitir al analista financiero de GETEC monitorear el inventario de solicitudes grupales retenidas por contingencias presupuestales o reparos de gestión (`flg_quiebre = 1`).
* **Criterios de Entrada (Filtros):** `codigo_solicitud` (alfanumérico, máx 14), `itemplan` (alfanumérico, máx 12), `idEstado`.
* **Lógica de Decisión y Reglas de Negocio:**
  * Validar sesión activa y verificar posesión del Permiso DB ID `453` (`MSG-MAS-OCG-003`).
  * Ejecutar consulta paginada serverSide sobre `solicitud_oc_bolsa` enlazando con `planobra_bolsa` donde `pb.flg_quiebre = 1`.
  * Desplegar columnas específicas de quiebre: Motivo de Quiebre (`m.motivoDesc`), Comentario Justificativo (`pb.comentario_quiebre`) y Fecha de Quiebre (`pb.fecha_quiebre`).
  * Renderizar en cada fila el botón de acción "Liberar Solicitud" (`.btn-liberar`) junto a los botones de Ver Hijos y Log.
* **Resultado y Efecto de Negocio:** Visualización completa de las solicitudes grupales en quiebre para su evaluación financiera.
* 📌 *Traza Legacy de Verificación:* `/SolicitudOcBolsa/getBandejaQuiebre` y `/SolicitudOcBolsa/listar` en `C_bandeja_quiebre_oc_bolsa.php`.

#### Capacidad 2: Inspección de Causa Raíz de Quiebre y Desglose Financiero de Hijos
* **Propósito Operativo:** Auditar en ventana modal la estructura económica de la bolsa en quiebre y el detalle de cada Itemplan hijo para identificar el origen del déficit.
* **Criterios de Entrada:** `itemplan_bolsa` de la fila seleccionada.
* **Lógica de Decisión y Reglas de Negocio:**
  * Validar que el código del Itemplan Grupal no sea nulo ni vacío (`MSG-MAS-OCG-006`).
  * Invocar `ItemplanBolsa/getDetalleIpHijosByIpBolsa` y desplegar `#modalDetalleHijos`.
  * Analizar la imputación financiera: verificar en qué elementos PEP 2 (CAPEX) o en qué combinatorias CECO/Cuenta (OPEX) se concentra el costo cotizado de los hijos.
  * Contrastar el monto acumulado del pie de tabla (`tfoot`) contra los techos presupuestales vigentes en SAP ERP.
* **Resultado y Efecto de Negocio:** Dictamen analítico fundamentado para proceder con la asignación de fondos o la liberación del quiebre.
* 📌 *Traza Legacy de Verificación:* `ItemplanBolsa/getDetalleIpHijosByIpBolsa` en `C_bandeja_quiebre_oc_bolsa.php`.

#### Capacidad 3: Dictamen Resolutivo y Liberación Transaccional de Quiebre de Bolsa
* **Propósito Operativo:** Reincorporar la solicitud de bolsa al circuito financiero activo una vez que los fondos han sido habilitados o la contingencia administrativa ha sido resuelta.
* **Criterios de Entrada:** `codigo_solicitud` e `itemplan_bolsa` de la solicitud en quiebre seleccionada.
* **Lógica de Decisión y Reglas de Negocio:**
  * Validar que los identificadores de solicitud e Itemplan existan y se encuentren en estado apto (`MSG-MAS-OCG-005`, `MSG-MAS-OCG-006`, `MSG-MAS-OCG-009`).
  * Solicitar confirmación interactiva mediante diálogo SweetAlert.
  * Ejecutar transacción atómica en backend (`trans_begin` / `trans_commit`):
     1. Actualizar `planobra_bolsa` revirtiendo `flg_quiebre = 0`, actualizando `fecha_upd` y registrando evento en `log_planobra_bolsa`.
     2. Actualizar `solicitud_oc_bolsa` restituyendo el estado a `1` (`PENDIENTE`) y registrando en `log_solicitud_oc_bolsa` con `tipo_movimiento = 5` (`LIBERACION_QUIEBRE`).
     3. Insertar registro de auditoría en `log_bandeja_quiebres_bolsa` asociando el ID del usuario de GETEC, timestamp actual y tipo de acción de liberación.
  * Notificar al operador: `"La solicitud ha sido liberada exitosamente."` (`MSG-MAS-OCG-012`).
  * Refrescar automáticamente la grilla de quiebres; la solicitud liberada desaparece de esta bandeja y reaparece disponible en la Bandeja Regular (`/SolicitudOcBolsa/getBandeja`) y en la interfaz de Atención Masiva (`/SolicitudOcBolsa/atencionMasiva`).
* **Resultado y Efecto de Negocio:** Bolsa presupuestal habilitada para su liquidación en SAP y emisión de Orden de Compra matriz.
* 📌 *Traza Legacy de Verificación:* `/SolicitudOcBolsa/liberarQuiebre` en `C_bandeja_quiebre_oc_bolsa.php`.

### 6.2 Criterios de Aceptación para Historias de Usuario (INVEST / BDD)

* **Escenario 1: Consulta de Solicitudes Retenidas en Quiebre Presupuestal:**
  * **Dado que** un analista de GETEC cuenta con sesión activa y permiso RBAC `453`,
  * **Cuando** accede a `/SolicitudOcBolsa/getBandejaQuiebre` y pulsa "Consultar",
  * **Entonces** el sistema consulta y despliega en `#table-consulta` únicamente las solicitudes con `flg_quiebre = 1`, mostrando para cada fila el Motivo de Quiebre, Comentario Justificativo, Fecha de Quiebre y el botón de acción "Liberar Solicitud" (`.btn-liberar`).

* **Escenario 2: Liberación Exitosa de Solicitud en Quiebre (Happy Path):**
  * **Dado que** una solicitud de bolsa se encuentra retenida en la Bandeja de Quiebres con `flg_quiebre = 1`,
  * **Cuando** el analista de GETEC hace clic en "Liberar Solicitud" (`.btn-liberar`) y confirma el diálogo interactivo,
  * **Entonces** el sistema ejecuta `liberarQuiebre` de forma transaccional, actualiza `flg_quiebre = 0` en `planobra_bolsa`, devuelve la solicitud al estado `PENDIENTE` (`estado = 1`), registra la auditoría en `log_bandeja_quiebres_bolsa`, notifica `"La solicitud ha sido liberada exitosamente."` (`MSG-MAS-OCG-012`) y retira la fila de la bandeja de quiebres.

* **Escenario 3: Bloqueo de Acceso por Ausencia de Permiso DB 453:**
  * **Dado que** un usuario autenticado no posee asignado el permiso DB `453`,
  * **Cuando** intenta navegar hacia `/SolicitudOcBolsa/getBandejaQuiebre`,
  * **Entonces** el sistema bloquea el acceso y lo redirige a la pantalla de login (`MSG-MAS-OCG-003`).

### 6.3 Matriz de Trazabilidad a Historias de Usuario (INVEST)

| Subflujo / Capacidad Origen | Código de Historia | Título Oficial de la Historia | Bounded Context | Tipo de Historia | Entregable / Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Capacidad 1: Consulta y Filtrado de Solicitudes de Bolsa en Quiebre** | `HU-MAS-092` | Consola de Consulta y Monitoreo Especializado de Solicitudes de Bolsa en Quiebre Presupuestal | `certificacion_compras` | Frontend / Operativo / Bandeja Especializada | `04_borradores/HU-MAS-092/` (`Draft`) |
| **Capacidad 2: Inspección de Causa Raíz y Desglose Financiero de Hijos** | `HU-MAS-093` | Inspección de Causa Raíz y Desglose Financiero de Obras Hijas en Solicitudes de Bolsa en Quiebre | `certificacion_compras` | Frontend / Modal / Auditoría Granular | `04_borradores/HU-MAS-093/` (`Draft`) |
| **Capacidad 3: Dictamen Resolutivo y Liberación Transaccional de Quiebre** | `HU-MAS-094` | Dictamen Resolutivo y Liberación Transaccional de Solicitudes de Bolsa en Quiebre Presupuestal | `certificacion_compras` | Frontend / Backend Transaccional / Liberación | `04_borradores/HU-MAS-094/` (`Draft`) |

