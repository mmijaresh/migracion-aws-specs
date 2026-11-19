---
id: "HU-FIJ-294"
title: "Aprobación Transaccional de Cancelación Definitiva de PO de Materiales con Asiento en LOG PO y Notificación TO BE"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-CANCELPO"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_cancelacion_po.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-293"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-053"
  - "RN-FIJ-054"
  - "RN-FIJ-055"
  - "RN-FIJ-VR-011"
  - "RN-FIJ-VR-013"
  - "RN-FIJ-VR-014"
legacy_reference:
  route: "/cancelPO"
  permission_db_id: 149
  endpoint: "controllers/cf_liquidacion/C_bandeja_cancelacion_po.php::cancelarPo"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Draft"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-294`  
> **Flujo Origen:** `FL-FIJ-RT-CANCELPO`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-294` (✅ Entregado)
* **Título de la Historia:** Aprobación Transaccional de Cancelación Definitiva de PO de Materiales con Asiento en LOG PO y Notificación TO BE (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Gestión VR / Bandeja Cancelación PO (`/cancelPO`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles autorizados: `TERRITORIO_PEX_GESTOR`, `TERRITORIO_PEX_CERTIFICADOR`, `TERRITORIO_PEX_HFC_OPERACIONES`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`, `ADMINISTRADOR`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Hacer clic en el botón de acción interactivo (ícono circular rojo con "X") de una orden pre-cancelada, visualizar el diálogo modal de advertencia ("¿Está seguro de realizar esta acción? Al aceptar, se cancelará la PO."), confirmar la operación pulsando "Aceptar", ejecutar la transacción atómica de baja en base de datos mutando el estado a "CANCELADO", liberando el compromiso presupuestal y reservas, insertando de forma inmutable la traza en la bitácora `LOG PO` del Detalle del ItemPlan y desplegando la notificación TO BE con el código explícito de la PO, (✅ Entregado)
* **Valor / Beneficio (Para):** Concluir formalmente el ciclo de vida de anulación de materiales sin riesgo de desalineación contable, garantizando no repudio mediante la identificación del gestor autorizador en el historial del expediente y removiendo reactivamente el registro de la grilla de pendientes. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):** Perfiles autorizados con Permiso DB ID 149 (`fija:po:cancel:approve`):
  * `TERRITORIO_PEX_GESTOR` (ID: 124)
  * `TERRITORIO_PEX_CERTIFICADOR` (ID: 150)
  * `TERRITORIO_PEX_HFC_OPERACIONES` (ID: 151)
  * `DESPLIEGUE_SOPORTE` (ID: 106)
  * `TI_SOPORTE` (ID: 149)
  * `ADMINISTRADOR` (ID: 4)
* **Segregación de Funciones (SoD):** Bloqueo perimetral a contratas (`SOD-FIJ-001`).
* **Principio de Operación Unidireccional (`RN-FIJ-VR-011`):** La interfaz y el backend solo proveen la función de **aprobación de cancelación**. No existe funcionalidad ni botón de rechazo o reversión a estados previos.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:po:cancel:approve`
  * **Claims Evaluados (ABAC):** `custom:segmento == "FIJA"`.
* **Comportamiento en Frontend (Angular 18+):** Despliegue de modal `mdlConfirmacionCancelacion` y feedback mediante notificación Toast TO BE.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `@PostMapping("/api/v1/fija/po/{codigo_po}/aprobar-cancelacion")` con `@Transactional(rollbackFor = Exception.class)` y `@PreAuthorize("hasAuthority('SCOPE_fija:po:cancel:approve')")`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Una vez que el Gestor TDP ha revisado en `HU-FIJ-293` que la justificación técnica de la orden pre-cancelada es procedente, debe autorizar su baja formal. Esta acción requiere consistencia transaccional (ACID) para actualizar la orden, desafectar el presupuesto del proyecto, liberar reservas logísticas y estampar la auditoría en el expediente matriz de la obra.
* **Paso previo en la operación:** El gestor localizó y auditó la orden pre-cancelada en la grilla de `HU-FIJ-293`.
* **Paso posterior en la operación:** La orden desaparece de la bandeja `/cancelPO`. El personal técnico y financiero visualiza la orden como "CANCELADO" en el Detalle del ItemPlan con su trazabilidad registrada en `LOG PO`.
* **Premisas de Estado:**
  * La orden debe encontrarse en estado `Pre-cancelado` al momento de confirmar la transacción.
* 🚫 **Fuera de Alcance:** La reactivación o des-cancelación de órdenes, y la anulación de órdenes de Mano de Obra (`MO`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnAccionCancelar` | Botón de Fila (Icono Circular Rojo con "X") | Sí | Abre diálogo modal de confirmación, dispara onClick | Despliega `mdlConfirmacionCancelacion` bloqueando fondo | ✅ Entregado |
| `mdlConfirmacionCancelacion` | Diálogo Modal Emergente | Sí | Contenedor de advertencia de cancelación | Modal centrado con backdrop estático | ✅ Entregado |
| `lblTituloConfirmacion` | Etiqueta / Texto | Sí | Título de advertencia | Texto fijo: `"¿Está seguro de realizar esta acción?"` | ✅ Entregado |
| `lblSubtituloConfirmacion` | Etiqueta / Texto | Sí | Subtítulo explicativo | Texto fijo: `"Al aceptar, se cancelará la PO."` | ✅ Entregado |
| `btnCancelarModal` | Botón de Acción Secundario | Sí | Aborta operación, dispara onClick | Cierra `mdlConfirmacionCancelacion` sin alterar la orden | ✅ Entregado |
| `btnAceptarCancelacion` | Botón de Acción Primario | Sí | Ejecuta transacción atómica, dispara onClick | Deshabilita control, muestra `spnCancelacion` e invoca backend | ✅ Entregado |
| `spnCancelacion` | Spinner de Progreso | No | Indicador de espera durante la mutación | Overlay bloqueante que impide dobles envíos | ✅ Entregado |
| `tstNotificacionExito` | Toast / Notificación Flotante | Sí | Despliega éxito TO BE con traza unívoca | Muestra `MSG-FIJ-606` con estilo verde durante 4 segundos | ✅ Entregado |
| `tstNotificacionError` | Toast / Notificación Flotante | No | Despliega error transaccional | Muestra `MSG-FIJ-607` ante fallo en base de datos | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Auditoría Transaccional | Inserción inmutable de auditoría con usuario, fecha y estados. | Auditoría |
| `RN-GLO-002` | Segregación SoD | Exclusivo para gestores autorizados de Integratel. | Seguridad |
| `RN-FIJ-053` | Justificación Obligatoria | Conserva el motivo y observación registrados al pre-cancelar. | Consistencia |
| `RN-FIJ-054` | Liberación de Compromiso Financiero | Desvincula `VALOR MAT` del presupuesto del proyecto y libera reservas. | Financiero / Logístico |
| `RN-FIJ-055` | Registro de Trazabilidad y Contexto | Estampa el usuario gestor TDP autorizador en la bitácora histórica. | No Repudio |
| `RN-FIJ-VR-011` | Flujo Unidireccional sin Rechazo | Solo admite aprobación de cancelación. No admite rechazo ni reversión. | Lógica Operativa |
| `RN-FIJ-VR-013` | Trazabilidad Atómica en LOG PO | Inserta asiento `CANCELADO` en la sección `LOG PO` del Detalle del ItemPlan. | Auditoría / Historial |
| `RN-FIJ-VR-014` | Estandarización TO BE | Feedback exitoso incorpora explícitamente el código de la PO cancelada. | Calidad UI |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Advertencia Previo:**  
  * `MSG-FIJ-604`: `"¿Está seguro de realizar esta acción? Al aceptar, se cancelará la PO."`
* **Mensaje de Éxito TO BE (Estandarizado):**  
  * `MSG-FIJ-606`: `"Operación Exitosa: Se aprobó la cancelación de la PO [CÓDIGO_PO] (ItemPlan: [CÓDIGO_ITEMPLAN]) correctamente."`
* **Mensaje de Error Transaccional:**  
  * `MSG-FIJ-607`: `"Error transaccional al cancelar la orden en base de datos. Se cancelaron los cambios."`
* **Mensaje de Concurrencia de Estado:**  
  * `MSG-FIJ-608`: `"La orden no se encuentra en estado Pre-cancelado habilitado para confirmación."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`mdlConfirmacionCancelacion` (Modal de Advertencia):**
  * *Estructura:* Modal centrado con icono de advertencia amarillo/rojo, título `lblTituloConfirmacion` (*"¿Está seguro de realizar esta acción?"*) y subtítulo `lblSubtituloConfirmacion` (*"Al aceptar, se cancelará la PO."*).
  * *Botón `btnCancelarModal`:* Cierra la ventana emergente y mantiene la orden en la grilla sin alteración.
  * *Botón `btnAceptarCancelacion`:* Deshabilita el botón, activa `spnCancelacion` y envía la orden a cancelación definitiva.
* **Cierre Limpio y Feedback TO BE (`RN-FIJ-VR-014`):**
  * Supera el mensaje genérico AS IS (*"Success / Se actualizó, correctamente!"*).
  * Despliega la notificación Toast con `MSG-FIJ-606`: *"Operación Exitosa: Se aprobó la cancelación de la PO [CÓDIGO_PO] (ItemPlan: [CÓDIGO_ITEMPLAN]) correctamente."*.
  * Cierra automáticamente el modal `mdlConfirmacionCancelacion`.
  * **Remueve reactivamente la fila** de la grilla sin recargar la página completa.

### 6.2 Lógica de Transacción Backend (Genesis / Spring Boot 3)

1. **Validación de Estado:** Verifica que la PO siga en estado `Pre-cancelado` (`SELECT estado FROM po WHERE codigo_po = :po FOR UPDATE`). Si mutó, aborta con `MSG-FIJ-608`.
2. **Mutación de Estado:** `UPDATE po SET estado = 'CANCELADO', fecha_cancelacion = NOW(), usuario_cancelacion = :gestor_tdp WHERE codigo_po = :po`.
3. **Liberación Financiera:** Desafecta el importe de materiales (`VALOR MAT`) de los compromisos presupuestales y libera reservas asociadas en SAP (`RN-FIJ-054`).
4. **Inserción en `LOG PO` del Detalle del ItemPlan (`RN-FIJ-VR-013`):**
   * `INSERT INTO log_po (codigo_po, itemplan, estado, fecha, usuario, motivo, observacion) VALUES (:po, :itemplan, 'CANCELADO', NOW(), :gestor_tdp, :motivo, :obs)`.
5. **Confirmación:** Retorna HTTP 200 OK con DTO de éxito conteniendo `codigo_po` e `itemplan`.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-294 @smoke @happy_path
Escenario: Aprobación transaccional exitosa de cancelación de PO con notificación TO BE y remoción de fila
  Dado que el Gestor TDP pulsa el botón interactivo "btnAccionCancelar" de la orden "2026-101360387" (ItemPlan "26-9938563197")
  Cuando se despliega el modal "mdlConfirmacionCancelacion"
  Y el gestor hace clic en "btnAceptarCancelacion"
  Entonces el backend procesa la baja atómica mutando el estado de la PO a "CANCELADO"
  Y libera el compromiso presupuestal y reservas de materiales
  Y asienta automáticamente el registro inmutable en la bitácora "LOG PO" del ItemPlan con el nombre del Gestor TDP
  Y el frontend cierra el modal de confirmación
  Y presenta la notificación Toast de éxito TO BE "MSG-FIJ-606" detallando la PO y el ItemPlan
  Y remueve reactivamente la fila aprobada de la grilla sin recargar la página.

@HU-FIJ-294 @alternative @cancelacion_dialogo
Escenario: Descarte de la operación desde el modal de advertencia
  Dado que el gestor tiene abierto el modal "mdlConfirmacionCancelacion"
  Cuando hace clic en el botón "btnCancelarModal" o presiona la tecla ESC
  Entonces el modal se cierra inmediatamente
  Y no se realiza ninguna modificación en la base de datos ni en el estado de la PO
  Y la orden se mantiene visible en la grilla en estado "Pre-cancelado".

@HU-FIJ-294 @negative @concurrencia_estado
Escenario: Bloqueo por concurrencia si la orden cambió de estado
  Dado que otro proceso o administrador alteró el estado de la PO mientras el gestor examinaba la grilla
  Cuando el gestor intenta confirmar la cancelación pulsando "btnAceptarCancelacion"
  Entonces el backend detecta que la orden ya no está en estado "Pre-cancelado"
  Y aborta la transacción retornando el mensaje "MSG-FIJ-608": "La orden no se encuentra en estado Pre-cancelado habilitado para confirmación."
  Y el frontend refresca la grilla para sincronizar los datos reales.
```\n