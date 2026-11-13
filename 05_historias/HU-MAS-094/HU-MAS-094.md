---
id: "HU-MAS-094"
title: "Dictamen Resolutivo y Liberación Transaccional de Solicitudes de Bolsa en Quiebre Presupuestal"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "certificacion_compras"
parent_flow: "FLUJO-MAS-ADM-QUIEBRE-OC-GRUPAL"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_oc_grupal.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-092"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-011"
  - "RN-MAS-022"
  - "RN-MAS-024"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "SolicitudOcBolsa/getBandejaQuiebre"
  permission_db_id: 453
  endpoint: "/SolicitudOcBolsa/liberarQuiebre"
target_architecture:
  frontend: "Angular 18+ (SweetAlert2 / Material Confirmation Dialog / Reactive Notification Toast)"
  backend: "Genesis / Spring Boot 3 (Java 21+ / @Transactional Service)"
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

# Historia de Usuario Unificada: HU-MAS-094

## Dictamen Resolutivo y Liberación Transaccional de Solicitudes de Bolsa en Quiebre Presupuestal

---

## 1. Definición y Metadatos de la Historia de Usuario

### 1.1 Ficha de Metadatos
* **Código de Historia:** `HU-MAS-094`
* **Título:** Dictamen Resolutivo y Liberación Transaccional de Solicitudes de Bolsa en Quiebre Presupuestal
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (+Despliegue)
* **Módulo:** Administrativo / Certificación y Compras - Orden de Compra IP Grupal
* **Bounded Context:** `certificacion_compras`
* **Dominio:** Más Despliegue (`mas_despliegue`)
* **Épica Madre:** `HL-134` (Mantenimiento de Presupuesto y Finanzas)
* **Flujo Relacionado:** [`FLUJO-MAS-ADM-QUIEBRE-OC-GRUPAL`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_oc_grupal.md)
* **Microservicio Target:** `ms-obras-mas-despliegue` (Puerto `8084`)
* **Prerrequisito Obligatorio:** [`HU-MAS-092`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-092/HU-MAS-092.md) (Consola de Consulta y Monitoreo Especializado de Solicitudes de Bolsa en Quiebre Presupuestal)
* **Estimación:** **8.00 Story Points** (24.00 horas estimadas totales)

### 1.2 Declaración de Valor (User Story)
* **Como:** Analista GETEC (Finanzas / Gestión Económica) / Supervisor de Finanzas.
* **Quiero:** Ejecutar una acción interactiva de liberación confirmada sobre una solicitud de Orden de Compra Grupal retenida en quiebre, restituyendo atómicamente la solicitud al estado `PENDIENTE` (`estado = 1`), desactivando la condición de quiebre (`flg_quiebre = 0`) en el Itemplan contenedor y registrando la auditoría inmutable de dictamen financiero.
* **Para:** Reincorporar formalmente la bolsa de compras al circuito regular de atención masiva ante SAP ERP una vez solventado el déficit presupuestario o subsanado el reparo de gestión, desbloqueando la emisión de la OC matriz y el posterior inicio de obras en campo.

### 1.3 Perfilamiento y Seguridad (OAuth2 / ABAC)
* **Roles RBAC Autorizados:** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Scope OAuth2 Requerido:** `mas_despliegue:solicitud_oc_grupal:quiebre:liberar` (Permiso DB Legacy 453).
* **Claims Evaluados (ABAC):** `custom:dominio == "mas_despliegue"`, `custom:can_liberar_quiebre == "true"`.

---

## 2. Alcance y Reglas de Negocio Aplicables

### 2.1 Resumen del Alcance
* **Dentro del Alcance:**
  * Acción de fila interactiva (`btnLiberarFila`) visible y habilitada para usuarios con privilegios en la Bandeja de Quiebres (`HU-MAS-092`).
  * Diálogo modal de confirmación crítica (`dlgConfirmarLiberacion` / SweetAlert2) que expone el código de solicitud, Itemplan contenedor y cuadro de texto opcional para justificación (`txtComentarioLiberacion`).
  * Transacción atómica en backend (`@Transactional(isolation = Isolation.READ_COMMITTED)`):
    1. Actualización en `obras.planobra_bolsa`: fijar `flg_quiebre = 0`, `fecha_liberacion = NOW()`, `usuario_liberacion = username`.
    2. Actualización en `certificacion_compras.solicitud_oc_bolsa`: fijar `estado = 1` (`PENDIENTE`), `tipo_movimiento = 5` (`LIBERACION_QUIEBRE`).
    3. Registro en `certificacion_compras.log_solicitud_oc_bolsa` con `tipo_movimiento = 5` (`LIBERACION_QUIEBRE`) y comentario.
    4. Inserción en `certificacion_compras.log_bandeja_quiebres_bolsa` con `flg_accion = 2` (`LIBERADO`).
  * Notificación toast de éxito (`MSG-MAS-OCG-012`) y remoción reactiva de la fila en la bandeja de quiebres sin requerir refresco completo de página.
  * Reincorporación inmediata de la solicitud a la Bandeja Regular (`HU-MAS-088`) y a la consola de Atención Masiva (`HU-MAS-085`).
* **Fuera del Alcance:**
  * Emisión directa de órdenes de compra en SAP ERP (gobernada por `HU-MAS-086`).
  * Modificación de partidas, montos o contratistas asignados a las obras hijas.

### 2.2 Reglas de Negocio (SSOT)

| Código | Nombre de Regla | Condición Lógica / Validación Algorítmica |
|---|---|---|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La liberación transaccional reincorpora la bolsa preservando íntegramente su configuración contable (PEP 2 en CAPEX o CECO/Cuenta/Línea en OPEX). |
| `RN-MAS-011` | Asociación Jerárquica Condicional a Itemplan Grupal | Al liberar la bolsa macro, se levanta la retención sobre todas las obras secundarias subordinadas, habilitando su avance conjunto. |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal y Costo Mínimo | El dictamen de liberación presupone que los fondos necesarios han sido garantizados financieramente en SAP ERP. |
| `RN-MAS-024` | Control de Quiebres en Circuitos Masivos de Compra | Al transicionar `flg_quiebre` a `0`, la solicitud queda inmediatamente habilitada para su procesamiento batch en Atención Masiva. |
| `RN-GLO-001` | Secuencia Obligatoria de Estados y Trazabilidad Inmutable | Transacción atómica e irreversible que registra auditoría inmutable con `tipo_movimiento = 5` en `log_solicitud_oc_bolsa` y `flg_accion = 2` en `log_bandeja_quiebres_bolsa`. |
| `RN-GLO-002` | Autenticación y Rol Activo RBAC/JWT | Exige sesión válida y posesión del scope `mas_despliegue:solicitud_oc_grupal:quiebre:liberar`. |

---

## 3. Criterios de Aceptación (Escenarios BDD en Gherkin)

```gherkin
# language: es
@HU-MAS-094 @smoke @happy_path
Escenario: Liberación transaccional exitosa de solicitud de bolsa en quiebre
  Dado que el Analista de GETEC tiene en pantalla la solicitud en quiebre "SOL-BOL-2026-0001" con "flg_quiebre = 1"
  Y cuenta con el scope "mas_despliegue:solicitud_oc_grupal:quiebre:liberar"
  Cuando hace clic en "Liberar Solicitud" ("btnLiberarFila") y confirma en el diálogo interactivo pulsando "Aceptar"
  Entonces el sistema ejecuta la transacción atómica en el backend:
    | Entidad                    | Campo Mutado          | Nuevo Valor                         |
    | planobra_bolsa             | flg_quiebre           | 0                                   |
    | solicitud_oc_bolsa         | estado                | 1 (PENDIENTE)                       |
    | solicitud_oc_bolsa         | tipo_movimiento       | 5 (LIBERACION_QUIEBRE)              |
    | log_bandeja_quiebres_bolsa | flg_accion            | 2 (LIBERADO)                        |
  Y muestra la notificación de éxito oficial "MSG-MAS-OCG-012" ("La solicitud ha sido liberada exitosamente.")
  Y cierra el diálogo de confirmación y retira inmediatamente la fila de la Bandeja de Quiebres

@HU-MAS-094 @negative @validation
Escenario: Rechazo de liberación por estado inválido de Itemplan Grupal
  Dado que la solicitud seleccionada corresponde a un Itemplan Grupal en estado TERMINADO o CANCELADO
  Cuando el usuario intenta procesar la liberación transaccional
  Entonces el sistema rechaza la operación en backend mediante validación de negocio
  Y retorna el mensaje de error catalogado "MSG-MAS-OCG-009" ("Estado de Itemplan Grupal inválido.")
  Y no aplica mutaciones en base de datos preservando la auditoría

@HU-MAS-094 @negative @security
Escenario: Intento de liberación sin privilegios RBAC suficientes
  Dado que un usuario sin el scope "mas_despliegue:solicitud_oc_grupal:quiebre:liberar" intenta ejecutar la liberación
  Cuando envía la petición hacia el endpoint de backend
  Entonces el backend intercepta la invocación y responde con código HTTP 403 Forbidden
  Y el frontend despliega el mensaje "MSG-MAS-OCG-003" impidiendo la transacción

@HU-MAS-094 @alternative @cancel
Escenario: Cancelación de la confirmación de liberación
  Dado que el analista ha abierto el diálogo de confirmación de liberación
  Cuando hace clic en el botón "Cancelar" ("btnCancelarLiberacion") o fuera del modal
  Entonces el sistema descarta el diálogo sin ejecutar llamadas al servidor
  Y mantiene la solicitud intacta en la grilla con "flg_quiebre = 1"
```

---

## 4. Contratos de Datos y Especificación Técnica

### 4.1 Endpoint REST
* **Método y Ruta:** `POST /api/v1/mas-despliegue/solicitudes-oc-grupal/quiebres/liberar`
* **Headers:** `Authorization: Bearer <JWT>`, `Content-Type: application/json`
* **Request Body (`LiberarQuiebreBolsaRequest`):**
  ```json
  {
    "codigoSolicitud": "SOL-BOL-2026-0001",
    "itemplanBolsa": "26-0110900010",
    "comentario": "Regularización presupuestal completada en SAP PS vía suplemento de crédito PEP."
  }
  ```
* **Response Body (`LiberarQuiebreBolsaResponse`):**
  ```json
  {
    "codigoSolicitud": "SOL-BOL-2026-0001",
    "itemplanBolsa": "26-0110900010",
    "nuevoEstado": 1,
    "estadoDescripcion": "PENDIENTE",
    "flgQuiebre": 0,
    "fechaLiberacion": "2026-11-11T19:50:00Z",
    "usuarioLiberacion": "CARLOS.ALVARADO",
    "mensaje": "La solicitud ha sido liberada exitosamente."
  }
  ```

---

## 5. Matriz de Trazabilidad y Dependencias

* **Historias Antecesoras:**
  * [`HU-MAS-092`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-092/HU-MAS-092.md) (Consola de Consulta y Monitoreo Especializado de Quiebres).
  * [`HU-MAS-093`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-093/HU-MAS-093.md) (Inspección de Causa Raíz y Obras Hijas en Quiebre).
* **Historias Sucesoras Directas:**
  * [`HU-MAS-085`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-085/HU-MAS-085.md) (Consola de Atención Masiva de Solicitudes OC Grupal).
  * [`HU-MAS-086`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-086/HU-MAS-086.md) (Liquidación Transaccional Batch de Solicitudes de Bolsa y Conciliación SAP).
* **Políticas Aplicadas:** `RN-MAS-010`, `RN-MAS-011`, `RN-MAS-022`, `RN-MAS-024`, `RN-GLO-001`, `RN-GLO-002`.

