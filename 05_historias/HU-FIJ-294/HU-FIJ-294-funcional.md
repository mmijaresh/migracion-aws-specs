---
id: "HU-FIJ-294"
title: "Especificación Funcional: Aprobación Transaccional de Cancelación Definitiva de PO de Materiales con Asiento en LOG PO y Notificación TO BE"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-CANCELPO"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_cancelacion_po.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-FIJ-293"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-053"
  - "RN-FIJ-054"
  - "RN-FIJ-055"
  - "RN-FIJ-081"
  - "RN-FIJ-VR-011"
  - "RN-FIJ-VR-013"
  - "RN-FIJ-VR-014"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-02"
---

# HU-FIJ-294 — Especificación Funcional: Aprobación Transaccional de Cancelación Definitiva de PO de Materiales con Asiento en LOG PO y Notificación TO BE

> **Módulo:** HubLean → Gestión VR → Bandeja Cancelación PO (`/cancelPO`)  
> **Flujo Origen:** `FL-FIJ-RT-CANCELPO`  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-11-30  

---

## 1. Resumen Ejecutivo y Metadatos de la Historia

| Atributo | Detalle Oficial |
| :--- | :--- |
| **Identificador Único** | `HU-FIJ-294` |
| **Título Funcional** | Aprobación Transaccional de Cancelación Definitiva de PO de Materiales con Asiento en `LOG PO` y Notificación TO BE |
| **Módulo del Sistema** | Gestión VR / Bandeja Cancelación PO (`/cancelPO`) |
| **Perfil Responsable (RACI)** | Gestor de Integratel (TDP) — 6 perfiles activos autorizados con Permiso `149` (exclusión total a contratas EECC) |
| **Permiso de Sistema** | Permiso de Acceso ID `149` (`Bandeja Cancelación PO`, Agrupador Padre `229` Gestión VR) |
| **Flujo de Negocio Vinculado** | `FL-FIJ-RT-CANCELPO` ([gestion_vr-bandeja_cancelacion_po.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_cancelacion_po.md)) |
| **Historia Precedente** | `HU-FIJ-293` (Consulta y Filtrado Multicriterio en Bandeja Cancelación PO de Materiales) |
| **Estado del Entregable** | `Generated` |

### Declaración de la Historia de Usuario (User Story)
**COMO** Gestor de Integratel (TDP) autorizado con Permiso `149`,  
**QUIERO** accionar el control interactivo `btnAccionCancelar` sobre una PO de materiales pre-cancelada en la bandeja `/cancelPO`, revisar y confirmar la advertencia en el diálogo modal `mdlConfirmacionCancelacion` (`"¿Está seguro de realizar esta acción? Al aceptar, se cancelará la PO."`), ejecutar de forma atómica la transición definitiva de la orden al estado `"CANCELADO"`, liberar el compromiso presupuestal y las reservas logísticas asociadas, asentar de manera inmutable el hito en la bitácora `LOG PO` del Detalle del ItemPlan con la identidad del gestor autorizador, y recibir la notificación formal TO-BE (`MSG-FIJ-606`) con remoción reactiva de la fila sin recargar la página,  
**PARA** cerrar formalmente el ciclo de anulación de materiales previniendo fugas presupuestales y desalineaciones contables, asegurar no repudio en el expediente de la obra y sustituir el diálogo defectuoso del sistema legacy por una retroalimentación profesional y trazable.

---

## 2. Contexto de Negocio y Alineación con el Flujo Operativo

Tras auditar en `HU-FIJ-293` el motivo, la observación técnica, la antigüedad original (`FECHA DE REGISTRO`) y el monto (`VALOR MAT.`) de una PO de materiales en estado `Pre-cancelado`, el Gestor TDP ejecuta la aprobación definitiva de su cancelación.

### Principios Operativos Clave
1. **Operación Estrictamente Unidireccional (`RN-FIJ-VR-011`):** Esta bandeja solo habilita la **aprobación definitiva de la cancelación**. No existe acción ni botón para rechazar la pre-cancelación ni para revertir la orden a estados previos (`Aprobado` o `Pre-aprobado`). Si el gestor considera que la baja no procede, simplemente cierra el diálogo modal y la orden permanece pendiente en bandeja hasta su coordinación administrativa.
2. **Atomicidad e Impacto Financiero-Logístico (`RN-FIJ-054`, `RN-FIJ-VR-013`):** Al confirmarse `"Aceptar"`, el sistema garantiza en una sola operación indivisible:
   - Mutación de estado de `Pre-cancelado` a **`CANCELADO`**.
   - Desafectación del importe económico (`VALOR MAT.`) del presupuesto del proyecto y liberación de reservas logísticas.
   - Asiento inmutable en la sección **`LOG PO`** del Detalle del ItemPlan registrando estado `CANCELADO`, fecha y hora exacta, usuario gestor TDP autorizador y copia fiel del motivo y observación ingresados originalmente (`RN-FIJ-053`, `RN-FIJ-055`).
   - Remoción inmediata de la fila en la grilla de pendientes (`/cancelPO`).
3. **Saneamiento de Retroalimentación TO-BE (`RN-FIJ-VR-014`):** El sistema heredado (AS-IS) desplegaba un diálogo genérico (`"Success"`) con un defecto de codificación HTML sin decodificar (`` `Se actualiz&oacute; correctamente!!` ``) y sin indicar qué PO ni qué ItemPlan fue afectado. El modelo TO-BE sustituye ese modal por la notificación formal `tstNotificacionExito` exhibiendo el código explícito de la PO y del ItemPlan (`MSG-FIJ-606`).

---

## 3. Actores y Matriz de Responsabilidades (SoD)

| Perfil Oficial Autorizado (Permiso `149`) | ID Perfil | Aprobación de Cancelación Definitiva | Responsabilidad de Negocio |
| :--- | :---: | :---: | :--- |
| **`TERRITORIO_PEX_GESTOR`** | `124` | Permitido | Aprueba cancelaciones definitivas de POs bajo su jurisdicción territorial. |
| **`TERRITORIO_PEX_CERTIFICADOR`** | `150` | Permitido | Valida ausencia de consumo de materiales y aprueba la anulación definitiva. |
| **`TERRITORIO_PEX_HFC_OPERACIONES`** | `151` | Permitido | Aprueba anulaciones técnicas de POs de materiales en planta externa HFC/FTTH. |
| **`DESPLIEGUE_SOPORTE`** | `106` | Permitido | Aprueba cancelaciones complejas y resuelve contingencias de despliegue. |
| **`TI_SOPORTE`** | `149` | Permitido | Control técnico de consistencia de estados y verificación de trazabilidad `LOG PO`. |
| **`ADMINISTRADOR`** | `4` | Permitido | Supervisión global y auditoría de operaciones. |
| **Empresas Colaboradoras (EECC)** | `127` | **Bloqueado (SoD)** | Excluidas totalmente (`RN-GLO-002`); no pueden aprobar cancelaciones de órdenes. |

---

## 4. Criterios de Aceptación (Escenarios BDD Gherkin)

### Escenario 1: Aprobación transaccional exitosa con notificación TO-BE y remoción reactiva de fila (Happy Path)
- **Dado que** un Gestor TDP autorizado acciona `btnAccionCancelar` sobre la PO `"2026-702300061"` (ItemPlan `"26-9938563197"`) en estado `Pre-cancelado`,
- **Cuando** se despliega el modal de advertencia `mdlConfirmacionCancelacion` con título `"¿Está seguro de realizar esta acción?"` y texto oficial TO-BE `"Al aceptar, se cancelará la PO."`,
- **Y** el gestor confirma presionando `btnAceptarCancelacion` (`"Aceptar"`),
- **Entonces** los controles del modal se deshabilitan momentáneamente mostrando el indicador de espera `spnCancelacion` para impedir dobles envíos,
- **Y** el sistema cambia el estado de la PO a `"CANCELADO"`, libera el compromiso presupuestal (`VALOR MAT.`) y sus reservas logísticas, y asienta automáticamente el registro inmutable en `LOG PO` del Detalle del ItemPlan con la identidad del gestor autorizador,
- **Y** cierra `mdlConfirmacionCancelacion`, despliega la notificación `tstNotificacionExito` con `MSG-FIJ-606`: `"Operación Exitosa: Se aprobó la cancelación de la PO 2026-702300061 (ItemPlan: 26-9938563197) correctamente."`,
- **Y** remueve reactivamente la fila aprobada de la grilla de `/cancelPO` sin recargar la página completa.

### Escenario 2: Descarte de la operación desde el modal de advertencia
- **Dado que** el gestor visualiza el diálogo modal `mdlConfirmacionCancelacion`,
- **Cuando** pulsa `btnCerrarModal` (`"Cerrar"`), `btnCerrarModalX` (`"x"`) o la tecla física `ESC`,
- **Entonces** el diálogo se cierra de inmediato,
- **Y** no se ejecuta ninguna modificación sobre el estado ni el presupuesto de la orden, permaneciendo visible en la grilla en estado `Pre-cancelado`.

### Escenario 3: Sustitución del diálogo legacy defectuoso por feedback formal TO-BE (`RN-FIJ-VR-014`)
- **Dado que** el gestor confirma la cancelación definitiva de una orden pre-cancelada,
- **Cuando** la operación culmina satisfactoriamente,
- **Entonces** el sistema omite el modal genérico legacy con defectos de codificación (`` `Se actualiz&oacute; correctamente!!` ``),
- **Y** despliega la notificación formal `MSG-FIJ-606` con ortografía normativa y códigos explícitos de PO e ItemPlan.

### Escenario 4: Verificación de asiento inmutable en `LOG PO` del Detalle del ItemPlan (`RN-FIJ-VR-013`)
- **Dado que** se aprobó la cancelación definitiva de la PO `"2026-702300061"`,
- **Cuando** un usuario autorizado consulta la sección `LOG PO` en el Detalle del ItemPlan de `"26-9938563197"`,
- **Entonces** verifica la existencia de un nuevo registro histórico con estado `"CANCELADO"`, marca temporal exacta de aprobación, usuario Gestor TDP autorizador y conservación íntegra del motivo y observación originales.

### Escenario 5: Control de concurrencia por cambio previo de estado (`MSG-FIJ-608`)
- **Dado que** mientras el gestor revisaba la bandeja otro proceso o gestor ya modificó el estado de la PO `"2026-702300061"`,
- **Cuando** el gestor confirma la cancelación pulsando `"Aceptar"`,
- **Entonces** el sistema detecta que la orden ya no se encuentra en estado `Pre-cancelado`,
- **Y** aborta la operación emitiendo `MSG-FIJ-608` (`"La orden no se encuentra en estado Pre-cancelado habilitado para confirmación."`) y refresca la grilla para reflejar el estado vigente.

### Escenario 6: Manejo de fallo transaccional con reversión íntegra (`MSG-FIJ-607`)
- **Dado que** ocurre un fallo inesperado durante la ejecución de la cancelación definitiva,
- **Cuando** el sistema detecta la anomalía antes de completar todos los pasos atómicos,
- **Entonces** revierte íntegramente los cambios parciales manteniendo la PO en `Pre-cancelado`,
- **Y** muestra la notificación de error `tstNotificacionError` con `MSG-FIJ-607` (`"Error transaccional al cancelar la orden en base de datos. Se cancelaron los cambios."`).

---

## 5. Especificación Detallada de Campos y Reglas de Interfaz

| Identificador UI | Tipo de Componente | Obligatorio | Texto / Formato Oficial TO-BE | Comportamiento Funcional |
| :--- | :--- | :---: | :--- | :--- |
| `btnAccionCancelar` | Control interactivo de fila | Sí | Columna 1 (`ACCIÓN`) en `HU-FIJ-293` | Captura el identificador de la PO y abre `mdlConfirmacionCancelacion`. |
| `mdlConfirmacionCancelacion` | Diálogo modal de confirmación | Sí | Backdrop bloqueante centrado | Ventana única de confirmación unidireccional (`RN-FIJ-VR-011`). |
| `lblTituloConfirmacion` | Etiqueta de encabezado | Sí | `"¿Está seguro de realizar esta acción?"` | Título de advertencia en cabecera del diálogo. |
| `btnCerrarModalX` | Control de cierre superior | No | Etiqueta `"x"` | Descarta la operación y cierra el diálogo sin alterar la orden. |
| `lblSubtituloConfirmacion` | Texto descriptivo | Sí | `"Al aceptar, se cancelará la PO."` (`MSG-FIJ-604`) | Normaliza gramaticalmente el texto AS-IS (`"Al aceptar, se cancelará el PO."`). |
| `btnCerrarModal` | Botón secundario | Sí | Etiqueta `"Cerrar"` | Aborta la cancelación, cierra el diálogo y conserva la fila intacta. |
| `btnAceptarCancelacion` | Botón primario | Sí | Etiqueta `"Aceptar"` | Deshabilita botones, activa `spnCancelacion` y ejecuta la baja definitiva. |
| `spnCancelacion` | Indicador de progreso | No | Indicador de carga bloqueante | Previene dobles envíos mientras se procesa la transacción. |
| `tstNotificacionExito` | Notificación Toast TO-BE | Sí | `MSG-FIJ-606` (duración 4 s) | Reemplaza al diálogo legacy defectuoso `mdlExitoAsIs` (`RN-FIJ-VR-014`). |
| `tstNotificacionError` | Notificación Toast de error | No | `MSG-FIJ-607` / `MSG-FIJ-608` | Informa fallos transaccionales o conflictos de concurrencia. |

---

## 6. Reglas de Negocio Oficiales

| Código Regla | Nombre Oficial | Condición Operativa y Comportamiento en la HU |
| :--- | :--- | :--- |
| `RN-GLO-001` | Auditoría Transaccional Inmutable | Toda aprobación de cancelación asienta registro inmutable con usuario, marca temporal y estados. |
| `RN-GLO-002` | Segregación SoD | Exclusivo para los 6 perfiles TDP con Permiso `149`; bloqueo total a contratas EECC. |
| `RN-FIJ-001` | Inmutabilidad de Estados Liquidados | Solo aplicable a POs de obras en curso, nunca liquidadas ni certificadas. |
| `RN-FIJ-053` | Conservación de Justificación Obligatoria | Preserva íntegramente en el historial el motivo y la observación registrados al pre-cancelar. |
| `RN-FIJ-054` | Liberación de Compromiso Financiero y Logístico | Desvincula `VALOR MAT.` del presupuesto de obra y libera reservas logísticas asociadas. |
| `RN-FIJ-055` | Registro de No Repudio del Autorizador | Estampa la identidad del Gestor TDP autorizador en la bitácora `LOG PO`. |
| `RN-FIJ-081` | Precondición de Encolamiento en `Pre-cancelado` | Solo se pueden confirmar órdenes de materiales que ingresaron en estado `Pre-cancelado` desde `HU-FIJ-028`. |
| `RN-FIJ-VR-011` | Flujo Unidireccional sin Rechazo | No existe acción de rechazo ni de reversión hacia estados anteriores en la bandeja. |
| `RN-FIJ-VR-013` | Trazabilidad Atómica en `LOG PO` | Inserta el asiento `CANCELADO` en la sección `LOG PO` del Detalle del ItemPlan dentro de la misma transacción. |
| `RN-FIJ-VR-014` | Estandarización de Feedback TO-BE | Sustituye el modal legacy defectuoso por notificación formal con códigos explícitos de PO e ItemPlan. |

---

## 7. Catálogo Oficial de Mensajes (Saneamiento AS-IS vs. TO-BE)

| Código | Tipo | Texto AS-IS (Legacy) | Texto Oficial Saneado TO-BE |
| :---: | :---: | :--- | :--- |
| **`MSG-FIJ-604`** | Advertencia | `"¿Está seguro de realizar esta acción? Al aceptar, se cancelará el PO."` | `"¿Está seguro de realizar esta acción? Al aceptar, se cancelará la PO."` |
| **`MSG-FIJ-605`** | Éxito Legacy (Deprecado) | `` `Success / Se actualiz&oacute; correctamente!!` `` | Sustituido formalmente por `MSG-FIJ-606` (`RN-FIJ-VR-014`). |
| **`MSG-FIJ-606`** | Éxito TO-BE | N/A | `"Operación Exitosa: Se aprobó la cancelación de la PO [CÓDIGO_PO] (ItemPlan: [CÓDIGO_ITEMPLAN]) correctamente."` |
| **`MSG-FIJ-607`** | Error Transaccional | N/A | `"Error transaccional al cancelar la orden en base de datos. Se cancelaron los cambios."` |
| **`MSG-FIJ-608`** | Conflicto Concurrencia | N/A | `"La orden no se encuentra en estado Pre-cancelado habilitado para confirmación."` |

---

## 8. Diagrama de Flujo de Interacción Funcional

```mermaid
flowchart TD
    Start(["🟢 Gestor TDP pulsa btnAccionCancelar (HU-FIJ-293)"]) --> OpenConfirm["Abrir mdlConfirmacionCancelacion<br/>MSG-FIJ-604: ¿Está seguro de realizar esta acción?<br/>Al aceptar, se cancelará la PO."]
    
    OpenConfirm --> Choice{"Decisión del Gestor"}
    
    Choice -- Cerrar / X / ESC --> Abort["Cerrar modal sin cambios<br/>PO permanece en Pre-cancelado"]
    Abort --> EndFlow(["🟢 Retorno a Bandeja Cancelación PO"])
    
    Choice -- Aceptar --> LockUI["Deshabilitar botones y mostrar spnCancelacion<br/>Ejecutar transacción atómica en backend"]
    
    LockUI --> CheckState{"¿PO sigue en estado<br/>Pre-cancelado?<br/>(Control Concurrencia)"}
    
    CheckState -- No --> Conflict["🔴 Abortar operación: MSG-FIJ-608<br/>Refrescar grilla para sincronizar estado"]
    Conflict --> EndFlow
    
    CheckState -- Sí --> AtomicTx["Transacción Atómica:<br/>1. Mutar estado a CANCELADO<br/>2. Liberar presupuesto y reservas (RN-FIJ-054)<br/>3. Asentar LOG PO inmutable (RN-FIJ-VR-013)"]
    
    AtomicTx --> TxOk{"¿Transacción exitosa?"}
    
    TxOk -- No (Error) --> Rollback["🔴 Rollback total: PO queda en Pre-cancelado<br/>Mostrar tstNotificacionError (MSG-FIJ-607)"]
    Rollback --> EndFlow
    
    TxOk -- Sí --> Success["Cerrar modal + Remover fila reactivamente de grilla<br/>Mostrar tstNotificacionExito (MSG-FIJ-606)"]
    Success --> EndFlow
```

---

## 9. Interacción con Historias Hermanas y Dependencias

```
┌─────────────────────────────────────────────────────────────────┐
│ HU-FIJ-028: Detalle del ItemPlan (Solicitud Pre-cancelación)    │
│ • Captura Motivo y Observación -> Estado Pre-cancelado          │
└────────────────────────────────┬────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────┐
│ HU-FIJ-293: Consulta y Filtrado en Bandeja Cancelación PO       │
│ • Auditoría en grilla optimizada de 13 columnas TO-BE           │
└────────────────────────────────┬────────────────────────────────┘
                                 │ (Clic en btnAccionCancelar)
                                 ▼
┌─────────────────────────────────────────────────────────────────┐
│ HU-FIJ-294: Aprobación Transaccional de Cancelación Definitiva  │
│ • Modal unidireccional de advertencia (RN-FIJ-VR-011)           │
│ • Mutación a CANCELADO + Liberación presupuestal (RN-FIJ-054)   │
│ • Asiento inmutable en LOG PO del ItemPlan (RN-FIJ-VR-013)      │
│ • Toast formal TO-BE (MSG-FIJ-606) y remoción reactiva de fila  │
└─────────────────────────────────────────────────────────────────┘
```

---

## 10. Evidencias Visuales de Referencia (Assets Locales)

### 10.1 Modal de Advertencia Previa a la Cancelación (`mdlConfirmacionCancelacion`)
![Mensaje de Validación Cancelación PO](assets/Mensaje%20de%20validación.png)
*Figura 1: Diálogo modal confirmatorio desplegado al accionar `btnAccionCancelar`, con advertencia y botones `"Cerrar"` y `"Aceptar"`.*

### 10.2 Diálogo de Confirmación Legacy AS-IS (Referencia de Saneamiento `RN-FIJ-VR-014`)
![Mensaje de Confirmación Legacy](assets/Mensaje%20de%20confirmación.png)
*Figura 2: Modal legacy evidenciando la entidad HTML sin decodificar (`` `Se actualiz&oacute; correctamente!!` ``) y ausencia de códigos de PO/ItemPlan, formalmente sustituido por `tstNotificacionExito` (`MSG-FIJ-606`) en TO-BE.*
