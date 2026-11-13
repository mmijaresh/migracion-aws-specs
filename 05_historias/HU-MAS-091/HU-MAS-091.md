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
status: "Generated"
priority: "Medium"
estimate_story_points: 8.00
estimated_hours:
  analysis: 8.00
  development: 10.00
  architecture: 2.00
  testing: 4.00
  total: 24.00
responsible: "Carlos Alvarado"
---

# Historia de Usuario Unificada: HU-MAS-091

## Desvío Preventivo y Retención por Quiebre Presupuestal de Solicitud de Bolsa

---

## 1. Definición y Metadatos de la Historia de Usuario

### 1.1 Ficha de Metadatos
* **Código de Historia:** `HU-MAS-091`
* **Título:** Desvío Preventivo y Retención por Quiebre Presupuestal de Solicitud de Bolsa
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (+Despliegue)
* **Módulo:** Administrativo / Certificación y Compras - Orden de Compra IP Grupal
* **Bounded Context:** `certificacion_compras`
* **Dominio:** Más Despliegue (`mas_despliegue`)
* **Épica Madre:** `HL-134` (Mantenimiento de Presupuesto y Finanzas)
* **Flujo Relacionado:** [`FLUJO-MAS-ADM-OC-BANDEJA-GRUPAL`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_grupal.md)
* **Microservicio Target:** `ms-obras-mas-despliegue` (Puerto `8084`)
* **Prerrequisito Obligatorio:** [`HU-MAS-088`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-088/HU-MAS-088.md) (Consola de Consulta y Monitoreo Multicriterio de Solicitudes de Orden de Compra Grupal)
* **Estimación:** **8.00 Story Points** (24.00 horas estimadas totales)

### 1.2 Declaración de Valor (User Story)
* **Como:** Gestor Móvil Telefónica / Gestor Integratel / Analista GETEC (Finanzas).
* **Quiero:** Desviar de forma justificada y transaccional una solicitud de orden de compra grupal en estado `PENDIENTE` hacia la Bandeja de Quiebres Grupales mediante una ventana modal interactiva, seleccionando la causal de quiebre del catálogo oficial de bolsas (`flg_tipo = 7`), redactando una justificación técnica obligatoria y confirmando la operación.
* **Para:** Suspender de inmediato la tramitación de compras de un grupo de obras ante insuficiencia presupuestal, reparos técnicos o discrepancias contractuales, retirando el registro de la bandeja regular y trasladándolo hacia el circuito de contingencias financieras sin perder la trazabilidad de auditoría.

### 1.3 Perfilamiento y Seguridad (OAuth2 / ABAC)
* **Roles RBAC Autorizados:** `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Scope OAuth2 Requerido:** `mas_despliegue:solicitud_oc_grupal:quiebre:write` (Permiso DB Legacy 452).
* **Claims Evaluados (ABAC):** `custom:segmento == "MAS_DESPLIEGUE"`.

---

## 2. Alcance y Reglas de Negocio Aplicables

### 2.1 Resumen del Alcance
* **Dentro del Alcance:**
  * Acción contextual por fila (`btnAccionEnviarQuiebre`) visible exclusivamente sobre solicitudes en estado `PENDIENTE` (1) y no retenidas previamente (`flg_quiebre = 0`).
  * Diálogo modal interactivo (`mdlEnviarQuiebreBolsa`) con formulario reactivo Angular 18+ que valida la selección obligatoria de causal (`cboMotivoQuiebreBolsa`) y justificación (`txtComentarioQuiebreBolsa`).
  * Carga asíncrona del catálogo de causales de quiebre especializadas en bolsas (`motivo` con `flg_tipo = 7`).
  * Diálogo modal de confirmación explícita (`dlgConfirmarEnvioQuiebre`) con texto oficial `MSG-MAS-CNF-091`.
  * Transacción atómica en backend (`@Transactional`): actualización de `planobra_bolsa` (`flg_quiebre = 1`, `fecha_quiebre = NOW()`, `comentario_quiebre`, `motivo_quiebre_id`), persistencia atómica en `log_solicitud_oc_bolsa` (`tipo_movimiento = 4` [ENVIO_QUIEBRE]), `log_planobra_bolsa` y `log_bandeja_quiebres_bolsa`.
  * Notificación toast de éxito (`MSG-MAS-SUC-091`) y remoción reactiva de la solicitud desviada de la grilla de consulta regular.
* **Fuera del Alcance:**
  * Liberación, resolución o cancelación del quiebre presupuestal (atendido en la Bandeja de Quiebres Grupales `HU-MAS-092`, `HU-MAS-094`).
  * Desvío de solicitudes individuales de obras unitarias.
  * Solicitudes que se encuentren en estado `ATENDIDO` (2) o `CANCELADO` (3).

### 2.2 Reglas de Negocio (SSOT)

| Código | Nombre de Regla | Condición Lógica / Validación Algorítmica |
|---|---|---|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | El desvío a quiebre aplica a bolsas tanto en régimen CAPEX como OPEX ante déficit de saldo o reparos normativos. |
| `RN-MAS-011` | Asociación Jerárquica Condicional a Itemplan Grupal | El quiebre retiene el contenedor macro (`planobra_bolsa`) y congela preventivamente la solicitud grupal asociada y sus obras hijas. |
| `RN-MAS-013` | Agrupación y Reglas de Presupuesto en OC Bolsa Móvil | La retención de la bolsa impide la emisión de órdenes de compra sobre el conjunto consolidado de obras secundarias. |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal y Contrato Marco | La causal de quiebre debe corresponder a insuficiencia de saldo proyectado o vencimiento de contrato marco de la contrata. |
| `RN-GLO-001` | Secuencia Obligatoria de Estados / Auditoría Inmutable | El desvío registra atómicamente la traza en `log_solicitud_oc_bolsa` (`tipo_movimiento = 4`), `log_planobra_bolsa` y `log_bandeja_quiebres_bolsa`. |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo | Exige sesión válida y posesión del scope `mas_despliegue:solicitud_oc_grupal:quiebre:write`. |

---

## 3. Criterios de Aceptación (Escenarios BDD en Gherkin)

```gherkin
# language: es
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

---

## 4. Contratos de Datos y Especificación Técnica

### 4.1 Endpoint REST
* **Método y Ruta:** `POST /api/v1/mas-despliegue/solicitudes-oc-grupal/{codigoSolicitud}/quiebre`
* **Headers:** `Authorization: Bearer <JWT>`, `Content-Type: application/json`
* **Request Body (`EnviarQuiebreBolsaRequest`):**
  ```json
  {
    "idMotivo": 42,
    "comentario": "Déficit presupuestal proyectado en el elemento PEP de Lima Metropolitana."
  }
  ```
* **Response Body (`EnviarQuiebreBolsaResponse`):**
  ```json
  {
    "codigoSolicitud": "SOL-BOL-2026-0001",
    "itemplanBolsa": "26-0110900010",
    "flgQuiebre": 1,
    "idMotivo": 42,
    "motivoDescripcion": "DÉFICIT PRESUPUESTAL SAP PS",
    "comentario": "Déficit presupuestal proyectado en el elemento PEP de Lima Metropolitana.",
    "fechaQuiebre": "2026-11-11T19:35:00Z",
    "usuarioQuiebre": "CARLOS.ALVARADO",
    "mensaje": "Se envió a quiebres con éxito."
  }
  ```

---

## 5. Matriz de Trazabilidad y Dependencias

* **Historias Prerrequisito:** [`HU-MAS-088`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-088/HU-MAS-088.md) (Consola de Monitoreo de Solicitudes de Bolsa).
* **Historias Sucesoras:**
  * [`HU-MAS-092`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-092/HU-MAS-092-input.md) (Consola de Monitoreo de Solicitudes de Bolsa en Quiebre Presupuestal).
  * [`HU-MAS-094`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-094/HU-MAS-094-input.md) (Dictamen Resolutivo y Liberación Transaccional de Solicitudes de Bolsa en Quiebre).
* **Políticas Aplicadas:** `RN-MAS-010`, `RN-MAS-011`, `RN-MAS-013`, `RN-MAS-022`, `RN-GLO-001`, `RN-GLO-002`.

