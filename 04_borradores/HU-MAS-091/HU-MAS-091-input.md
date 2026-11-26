---
id: "HU-MAS-091"
title: "Desvío Preventivo y Retención por Quiebre Presupuestal de Solicitud de Bolsa"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "certificacion_compras"
parent_flow: "FLUJO-MAS-ADM-OC-BANDEJA-GRUPAL"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_grupal.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-088"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-011"
  - "RN-MAS-013"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "SolicitudOcBolsa/getBandeja"
  permission_db_id: 452
  endpoint: "SolicitudBolsa/enviarQuiebre"
target_architecture:
  frontend: "Angular 18+ (Material Dialog / Reactive Justification Form / SweetAlert Confirmation)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-091`  
> **Flujo Origen:** `FLUJO-MAS-ADM-OC-BANDEJA-GRUPAL`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-091` (✅ Entregado)
* **Título de la Historia:** Desvío Preventivo y Retención por Quiebre Presupuestal de Solicitud de Bolsa (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Certificación y Compras - Orden de Compra IP Grupal (✅ Entregado)
* **Rol de Usuario (Como):** Gestor Móvil Telefónica / Gestor Integratel / Analista GETEC (Finanzas) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Desviar de forma justificada y transaccional una solicitud de orden de compra grupal en estado PENDIENTE hacia la Bandeja de Quiebres Grupales mediante una ventana modal interactiva, seleccionando la causal de quiebre del catálogo oficial de bolsas (`flg_tipo = 7`), redactando una justificación técnica obligatoria y confirmando la operación (✅ Entregado)
* **Valor / Beneficio (Para):** Suspender de inmediato la tramitación de compras de un grupo de obras ante insuficiencia presupuestal, reparos técnicos o discrepancias contractuales, retirando el registro de la bandeja regular y trasladándolo hacia el circuito de contingencias financieras sin perder la trazabilidad de auditoría (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  * **Desvío a Quiebre:** `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:solicitud_oc_grupal:quiebre:write`.
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
* **Comportamiento en Frontend (Angular 18+):** Acción contextual por fila (`btnAccionEnviarQuiebre`) visible exclusivamente sobre solicitudes en estado `PENDIENTE` (1). Modal reactivo `mdlEnviarQuiebreBolsa` con selector de motivos cargado asíncronamente y textarea con validación en tiempo real de longitud mínima (10 caracteres). Diálogo de confirmación previo al envío.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `/api/v1/mas-despliegue/solicitudes-oc-grupal/{codigoSolicitud}/quiebre` (POST) protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:solicitud_oc_grupal:quiebre:write')")`. Valida estado PENDIENTE de la solicitud y no encontrarse en quiebre previo (`flg_quiebre == 0`). Ejecuta bajo `@Transactional`: actualiza `planobra_bolsa` (`flg_quiebre = 1`, `fecha_quiebre = NOW()`, `comentario_quiebre`, `motivo_quiebre_id`), inserta en `log_solicitud_oc_bolsa` (`tipo_movimiento = 4` [ENVIO_QUIEBRE]) y persiste en `log_bandeja_quiebres_bolsa`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Cuando un gestor o finanzas detecta que una bolsa de compras no cuenta con saldo suficiente en su PEP o Línea OPEX, o presenta observaciones en sus contratos marco, debe retener la tramitación para evitar que sea atendida erróneamente en SAP ERP. El desvío preventivo a quiebre congela la solicitud y la traslada a la bandeja de contingencias.
* **Paso previo en la operación:** Consulta de la solicitud en estado `PENDIENTE` en la bandeja principal (`HU-MAS-088`).
* **Paso posterior en la operación:** Gestión, regularización o liberación presupuestal en la Bandeja de Quiebres Grupales (`/SolicitudOcBolsa/getBandejaQuiebre`).
* **Premisas de Estado:** La solicitud debe estar estrictamente en estado 1 (`PENDIENTE`) y el contenedor no debe encontrarse en estado `CANCELADO` ni `TERMINADO`.
* 🚫 **Fuera de Alcance:**
  * Gestión, liberación o cancelación del quiebre (atendido en Bandeja de Quiebres Grupales).
  * Desvío de solicitudes de compra unitarias no agrupadas en bolsa.
  * Solicitudes ya atendidas (`estado = 2`) o canceladas (`estado = 3`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`pnl`, `lbl`, `txt`, `cbo`, `btn`, `tbl`, `mdl`, `frm`, `dlg`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlEnviarQuiebreBolsa` | Diálogo Modal (MatDialog) | **Sí** | Contenedor modal para el desvío preventivo a quiebre. | Bloquea backdrop; cierre mediante Cancelar o Escape. | ✅ Entregado |
| `frmEnviarQuiebreBolsa` | Formulario Reactivo | **Sí** | Gestiona los estados y validaciones de motivo y comentario. | Inválido hasta seleccionar motivo e ingresar texto justificado. | ✅ Entregado |
| `lblCodigoSolicitudQuiebre`| Etiqueta de Solo Lectura | **Sí** | Código correlativo de la solicitud a desviar. | Tipografía monospace no editable. | ✅ Entregado |
| `lblItemplanBolsaQuiebre` | Etiqueta de Solo Lectura | **Sí** | Código del Itemplan contenedor de la bolsa. | Tipografía monospace no editable. | ✅ Entregado |
| `cboMotivoQuiebreBolsa` | Selector Dropdown (Select2) | **Sí** | Selecciona la causal de quiebre. Dispara `selectionChange`. | Carga catálogo de motivos de bolsa (`motivo` con `flg_tipo = 7`). Obligatorio (`MSG-MAS-OCG-007`). | ✅ Entregado |
| `txtComentarioQuiebreBolsa`| Cuadro de Texto Multilínea | **Sí** | Captura la justificación operativa del desvío. Dispara `input`, `blur`. | Textarea de 5 líneas, obligatorio (`MSG-MAS-OCG-008`). Sanitiza saltos de línea y dobles espacios. | ✅ Entregado |
| `dlgConfirmarEnvioQuiebre` | Diálogo de Confirmación | **Sí** | Solicita confirmación explícita antes de la persistencia. | SweetAlert: "¿Está seguro de enviar la solicitud a quiebre presupuestal?" con botones Sí/No. | ✅ Entregado |
| `btnConfirmarEnvioQuiebre` | Botón de Acción Principal | **Sí** | Dispara confirmación y envía la petición al backend. Dispara `onClick`, `submit`. | Deshabilitado si el formulario es inválido o durante el envío. | ✅ Entregado |
| `btnCancelarModalQuiebre` | Botón de Descarte | **No** | Cierra el diálogo modal sin desviar la solicitud. Dispara `onClick`. | Descarta cambios locales y cierra la ventana emergente. | ✅ Entregado |
| `spnEnviandoQuiebre` | Indicador de Progreso | **No** | Informa el estado de guardado asíncrono. | Spinner sobre el botón de envío para evitar doble clic. | ✅ Entregado |
| `tstNotificacionEnvioQuiebre`| Notificación Toast | **No** | Alerta visual tras desvío exitoso o error transaccional. | Toast verde de éxito o rojo ante fallos de base de datos. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | El desvío a quiebre aplica a bolsas CAPEX u OPEX ante déficit de saldo o reparos normativos. | Gobernanza de Fondos |
| `RN-MAS-011` | Asociación Jerárquica Condicional a Itemplan Grupal | El quiebre afecta al contenedor macro (`planobra_bolsa`) y congela la solicitud grupal asociada. | Integridad Jerárquica |
| `RN-MAS-013` | Agrupación y Reglas de Presupuesto en OC Bolsa Móvil | La retención de la bolsa impide la emisión de órdenes de compra sobre el conjunto de obras hijas. | Bloqueo Preventivo |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal y Contrato Marco | Causal típica de quiebre: insuficiencia presupuestal proyectada o vencimiento del contrato marco de la contrata. | Control Financiero |
| `RN-GLO-001` | Secuencia Obligatoria de Estados / Auditoría Inmutable | El desvío registra atómicamente la traza en `log_solicitud_oc_bolsa` (`tipo_movimiento = 4`), `log_planobra_bolsa` y `log_bandeja_quiebres_bolsa`. | Auditoría y Trazabilidad |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión activa y posesión del scope `mas_despliegue:solicitud_oc_grupal:quiebre:write`. | Seguridad y Control de Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-091`  
  *Texto oficial:* `"Se envió a quiebres con éxito."`
* **Mensaje de Confirmación:** `MSG-MAS-CNF-091`  
  *Texto oficial:* `"¿Está seguro de enviar la solicitud a quiebre presupuestal?"`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-OCG-001`: `"Su sesión ha expirado, ingrese nuevamente."`
  * `MSG-MAS-OCG-007`: `"Motivo inválido."`
  * `MSG-MAS-OCG-008`: `"Comentario inválido."`
  * `MSG-MAS-OCG-009`: `"Estado de Itemplan Grupal inválido."`
  * `MSG-MAS-ERR-091`: `"Hubo un error al enviar la solicitud a quiebres."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`mdlEnviarQuiebreBolsa` (Modal de Desvío):**
  * *Función Operativa:* Se invoca al pulsar el botón "Enviar a Quiebre" (`.btn-quiebre`) en filas con estado `PENDIENTE`.
  * *Comportamiento:* Carga el catálogo de motivos filtrado por `flg_tipo = 7` mediante `/api/v1/mas-despliegue/motivos?tipo=7`.
* **`txtComentarioQuiebreBolsa` (Justificación):**
  * *Función Operativa:* Captura el sustento técnico del desvío.
  * *Validación:* Limpia espacios en blanco redundantes y saltos de línea repetidos.
* **`btnConfirmarEnvioQuiebre` (Transmisión Atómica):**
  * *Comportamiento:* Despliega `dlgConfirmarEnvioQuiebre`. Al confirmar, envía la petición, muestra spinner, cierra el modal, dispara el toast `MSG-MAS-SUC-091` y actualiza la bandeja principal retirando la fila (`flg_quiebre = 1`).

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Modal centrado con cabecera de advertencia (color ámbar/naranja), cuerpo estructurado con selector desplegable y textarea con contador de caracteres.
* **Manejo de Estado Reactivo:** Formulario reactivo (`FormGroup`) con validadores requeridos.
* **Flujo de Interacción:**
  1. En la bandeja principal (`HU-MAS-088`), el operador pulsa "Enviar a Quiebre" sobre una solicitud pendiente.
  2. Se abre `mdlEnviarQuiebreBolsa` con los catálogos cargados.
  3. El usuario selecciona la causal de quiebre e ingresa la justificación.
  4. Pulsa "Confirmar"; el diálogo modal solicita confirmación definitiva.
  5. El backend actualiza la entidad `planobra_bolsa` y registra los logs de auditoría.
  6. El modal se cierra, la notificación de éxito informa el desvío y la grilla se refresca automáticamente.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-091 @smoke @happy_path @send_to_quiebre
Escenario: Desvío preventivo exitoso de solicitud de bolsa a quiebre presupuestal
  Dado que el gestor visualiza la solicitud "SOL-BOL-2026-0001" en estado "PENDIENTE" en la bandeja
  Cuando pulsa el botón "Enviar a Quiebre" (.btn-quiebre)
  Entonces el sistema abre el diálogo modal "mdlEnviarQuiebreBolsa"
  Y carga el catálogo de motivos correspondiente a bolsas (flg_tipo = 7)
  Cuando el operador selecciona el motivo "DÉFICIT PRESUPUESTAL SAP PS" en "cboMotivoQuiebreBolsa"
  Y escribe "Falta disponibilidad de fondos en el elemento PEP 1 asignado" en "txtComentarioQuiebreBolsa"
  Y presiona el botón "btnConfirmarEnvioQuiebre"
  Y confirma la acción en el diálogo confirmatorio "dlgConfirmarEnvioQuiebre"
  Entonces el sistema ejecuta la actualización transaccional en base de datos
  Y actualiza "flg_quiebre = 1" en la entidad "planobra_bolsa"
  Y persiste los logs en "log_solicitud_oc_bolsa" (tipo_movimiento = 4) y "log_bandeja_quiebres_bolsa"
  Y cierra el diálogo modal
  Y muestra la notificación de éxito "MSG-MAS-SUC-091" ("Se envió a quiebres con éxito.")
  Y la grilla principal refresca la vista, retirando la solicitud desviada

@HU-MAS-091 @negative @validation_required_fields
Escenario: Bloqueo de envío ante omisión de motivo o comentario de justificación
  Dado que el operador abrió el modal de quiebre
  Cuando intenta pulsar "btnConfirmarEnvioQuiebre" sin seleccionar un motivo o dejando el comentario vacío
  Entonces el botón de envío permanece deshabilitado
  Y los campos vacíos se resaltan con mensaje de error de campo obligatorio

@HU-MAS-091 @negative @invalid_state
Escenario: Rechazo de desvío ante solicitud en estado no apto
  Dado que una solicitud de bolsa se encuentra en estado "TERMINADO" o "CANCELADO"
  Cuando se envía la petición de envío a quiebre
  Entonces el backend intercepta y rechaza la operación con código HTTP 400 Bad Request
  Y responde con el mensaje "MSG-MAS-OCG-009" ("Estado de Itemplan Grupal inválido.")
  Y no altera el estado de la bolsa en base de datos

@HU-MAS-091 @alternative @cancel
Escenario: Cancelación voluntaria del desvío sin guardar cambios
  Dado que el operador completó el motivo y justificación en el modal
  Cuando pulsa el botón "btnCancelarModalQuiebre" o presiona la tecla Escape
  Entonces el diálogo se cierra de forma inmediata
  Y la solicitud permanece intacta en estado regular en la bandeja principal
```
