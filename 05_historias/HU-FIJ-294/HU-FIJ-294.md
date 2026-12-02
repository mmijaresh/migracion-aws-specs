---
id: "HU-FIJ-294"
title: "Aprobación Transaccional de Cancelación Definitiva de PO de Materiales con Asiento en LOG PO y Notificación TO BE"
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
technical_stack:
  frontend: "Angular 18+ (Standalone Components / MatDialog / Signals / Toast TO-BE)"
  backend: "Spring Boot 3.3.x (Java 21 LTS / JPA Pessimistic Lock / Transactional Outbox)"
  database: "Amazon Aurora PostgreSQL 16 (Serverless v2 Writer)"
  messaging: "Amazon MSK (Kafka) — Liberación Reservas SAP"
last_updated: "2026-12-02"
---

# HU-FIJ-294 — Aprobación Transaccional de Cancelación Definitiva de PO de Materiales con Asiento en LOG PO y Notificación TO BE

## Sección 1: Resumen Ejecutivo e Historia de Usuario

| Atributo | Valor Oficial |
| :--- | :--- |
| **Código Historia** | `HU-FIJ-294` |
| **Épica Madre** | `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR) |
| **Dominio de Negocio** | `fija` (Red Fija y Despliegue) |
| **Bounded Context** | `gestion_vr` (Gestión de Vales de Reserva y Materiales) |
| **Flujo Asociado** | `FL-FIJ-RT-CANCELPO` |
| **Ruta del Flujo** | [gestion_vr-bandeja_cancelacion_po.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_cancelacion_po.md) |
| **Historia Precedente** | `HU-FIJ-293` (Consulta y Filtrado Multicriterio en Bandeja Cancelación PO) |
| **Estado Actual** | `Generated` |
| **Prioridad** | Alta |

### Narrativa de la Historia de Usuario
**COMO** Gestor de Integratel (TDP) autorizado con Permiso `149`,  
**QUIERO** accionar el control `btnAccionCancelar` sobre una PO de materiales pre-cancelada en `/cancelPO`, confirmar la advertencia en el modal `mdlConfirmacionCancelacion` (`"¿Está seguro de realizar esta acción? Al aceptar, se cancelará la PO."`), ejecutar la transacción atómica de baja cambiando el estado a `"CANCELADO"`, liberando el compromiso presupuestal y las reservas logísticas, asentando la traza inmutable en `LOG PO` del Detalle del ItemPlan y recibiendo la notificación formal TO-BE (`MSG-FIJ-606`) con remoción reactiva de la fila,  
**PARA** concluir el ciclo de anulación de materiales con integridad financiera, no repudio y retroalimentación libre de errores de codificación heredados.

### Alcance de la Historia
- **Dentro del Alcance:**
  - Acceso exclusivo para los 6 perfiles TDP autorizados con Permiso `149` (`SCOPE_fija:po:cancel:approve`) y bloqueo SoD a contratistas EECC.
  - Operación estrictamente unidireccional (`RN-FIJ-VR-011`): solo aprobación de cancelación, sin botón ni flujo de rechazo/reversión.
  - Modal de advertencia `mdlConfirmacionCancelacion` (`MSG-FIJ-604`) con controles `"Cerrar"`, `"x"` / `ESC` y `"Aceptar"` (con spinner bloqueante `spnCancelacion`).
  - Transacción ACID con bloqueo pesimista `FOR UPDATE`, control de concurrencia `409 Conflict` (`MSG-FIJ-608`), liberación presupuestal (`RN-FIJ-054`), asiento inmutable en `LOG PO` (`RN-FIJ-VR-013`, `RN-FIJ-053`, `RN-FIJ-055`) y publicación Outbox a Amazon MSK para SAP.
  - Sustitución del diálogo legacy defectuoso (`` `Se actualiz&oacute; correctamente!!` ``) por notificación Toast TO-BE `MSG-FIJ-606` con códigos de PO e ItemPlan (`RN-FIJ-VR-014`) y remoción inmediata de la fila en `HU-FIJ-293`.
- **Fuera del Alcance:**
  - Consulta multicriterio de la bandeja (`HU-FIJ-293`), reactivación de POs canceladas y órdenes de Mano de Obra (`MO`).

### Flujo Operativo Funcional

```mermaid
flowchart TD
    Start(["🟢 Gestor TDP pulsa btnAccionCancelar (HU-FIJ-293)"]) --> Confirm{"mdlConfirmacionCancelacion (MSG-FIJ-604)<br/>¿Aceptar o Cerrar?"}
    Confirm -- Cerrar / X / ESC --> EndFlow(["🟢 PO sigue en Pre-cancelado"])
    Confirm -- Aceptar --> CheckState{"¿PO sigue en Pre-cancelado?<br/>(FOR UPDATE)"}
    CheckState -- No --> Err409["🔴 MSG-FIJ-608 + Refrescar grilla"]
    Err409 --> EndFlow
    CheckState -- Sí --> AtomicTx["TX ACID: Estado CANCELADO + Liberar presupuesto<br/>+ Asentar LOG PO + Outbox MSK"]
    AtomicTx --> TxOk{"¿Éxito?"}
    TxOk -- No --> Rollback["🔴 Rollback + MSG-FIJ-607"]
    Rollback --> EndFlow
    TxOk -- Sí --> Toast["Toast MSG-FIJ-606 + Remover fila en caliente"]
    Toast --> EndFlow
```

---

## Sección 2: Criterios de Aceptación (Escenarios BDD Gherkin)

### Escenario 1: Aprobación transaccional exitosa con Toast TO-BE y remoción reactiva (Happy Path)
- **Dado que** el Gestor TDP acciona `btnAccionCancelar` sobre `"2026-702300061"` (ItemPlan `"26-9938563197"`),
- **Cuando** confirma `"Aceptar"` en `mdlConfirmacionCancelacion`,
- **Entonces** la PO muta a `"CANCELADO"`, libera compromiso presupuestal y reservas, asienta el registro inmutable en `LOG PO`, muestra `MSG-FIJ-606` y remueve la fila sin recargar la página.

### Escenario 2: Descarte limpio desde `"Cerrar"`, `"x"` o `ESC`
- **Dado que** el modal `mdlConfirmacionCancelacion` está abierto,
- **Cuando** se pulsa `"Cerrar"`, `"x"` o `ESC`,
- **Entonces** el diálogo se cierra sin modificar la base de datos ni el estado `Pre-cancelado`.

### Escenario 3: Sustitución del modal defectuoso AS-IS (`RN-FIJ-VR-014`)
- **Dado que** la cancelación se completa exitosamente,
- **Entonces** se omite el diálogo legacy `` `Se actualiz&oacute; correctamente!!` `` y se muestra `MSG-FIJ-606` con PO e ItemPlan explícitos.

### Escenario 4: Bloqueo por concurrencia (`MSG-FIJ-608`) y rollback ante error (`MSG-FIJ-607`)
- **Dado que** otro proceso alteró el estado de la PO antes de confirmar,
- **Entonces** el backend retorna HTTP `409 Conflict` con `MSG-FIJ-608` y refresca la grilla; ante fallo de persistencia realiza rollback completo emitiendo `MSG-FIJ-607`.

---

## Sección 3: Reglas de Negocio Oficiales y Catálogo de Mensajes

### 3.1 Reglas de Negocio Oficiales

| Código Regla | Nombre Oficial | Condición Operativa |
| :--- | :--- | :--- |
| `RN-GLO-001` | Auditoría Transaccional | Trazabilidad inmutable de usuario, timestamp y estados. |
| `RN-GLO-002` | Segregación SoD | Exclusivo 6 perfiles TDP con Permiso `149`; bloqueo a EECC. |
| `RN-FIJ-001` | Inmutabilidad Liquidados | Solo sobre obras en curso (no liquidadas). |
| `RN-FIJ-053` | Justificación Obligatoria | Conserva motivo y observación de pre-cancelación en el historial. |
| `RN-FIJ-054` | Liberación Presupuestal | Desvincula `VALOR MAT.` y libera reservas logísticas. |
| `RN-FIJ-055` | No Repudio Autorizador | Estampa usuario Gestor TDP autorizador en `LOG PO`. |
| `RN-FIJ-081` | Precondición `Pre-cancelado` | Solo POs de materiales encoladas desde `HU-FIJ-028`. |
| `RN-FIJ-VR-011` | Flujo Unidireccional | Solo aprobación de cancelación; sin rechazo ni reversión. |
| `RN-FIJ-VR-013` | Trazabilidad en `LOG PO` | Inserta asiento `CANCELADO` en `LOG PO` del Detalle del ItemPlan. |
| `RN-FIJ-VR-014` | Feedback Estandarizado TO-BE | Toast con PO e ItemPlan eliminando erratas HTML del legacy. |

### 3.2 Catálogo Oficial de Mensajes

| Código | Texto Oficial TO-BE |
| :---: | :--- |
| **`MSG-FIJ-604`** | `"¿Está seguro de realizar esta acción? Al aceptar, se cancelará la PO."` |
| **`MSG-FIJ-606`** | `"Operación Exitosa: Se aprobó la cancelación de la PO [CÓDIGO_PO] (ItemPlan: [CÓDIGO_ITEMPLAN]) correctamente."` |
| **`MSG-FIJ-607`** | `"Error transaccional al cancelar la orden en base de datos. Se cancelaron los cambios."` |
| **`MSG-FIJ-608`** | `"La orden no se encuentra en estado Pre-cancelado habilitado para confirmación."` |

---

## Sección 4: Especificación Técnica y Contratos OpenAPI

### 4.1 Contrato REST (OpenAPI 3.0)
- `POST /api/v1/fija/po/{codigo_po}/aprobar-cancelacion` (`@PreAuthorize("hasAuthority('SCOPE_fija:po:cancel:approve') and !hasRole('EECC')")`): Ejecuta `@Transactional(rollbackFor = Exception.class)` con `SELECT ... FOR UPDATE`, mutación a `CANCELADO`, desafectación presupuestal, asiento en `fija_gestion_vr.log_po` y publicación Outbox `fija.po.cancelacion.aprobada` en Amazon MSK.

### 4.2 Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor TDP (Permiso 149)
    participant Angular as SPA Angular 18+
    participant Backend as Spring Boot 3.3
    participant Aurora as Aurora PostgreSQL 16 (Writer)
    participant Kafka as Amazon MSK / SAP

    Gestor->>Angular: Confirma "Aceptar" en mdlConfirmacionCancelacion
    Angular->>Backend: POST /api/v1/fija/po/{codigo_po}/aprobar-cancelacion
    Backend->>Aurora: TX FOR UPDATE + UPDATE CANCELADO + Liberar Presupuesto + INSERT log_po + Outbox
    Aurora-->>Backend: COMMIT ACID
    Backend->>Kafka: Publica fija.po.cancelacion.aprobada
    Backend-->>Angular: 200 OK (MSG-FIJ-606)
    Angular-->>Gestor: Cierra modal, remueve fila y muestra Toast MSG-FIJ-606
```

---

## Sección 5: Trazabilidad, Dependencias y Evidencias Visuales

### 5.1 Matriz de Trazabilidad
- **Módulo:** HubLean → Gestión VR → Bandeja Cancelación PO (`/cancelPO`).
- **Flujo Madre:** `FL-FIJ-RT-CANCELPO` ([gestion_vr-bandeja_cancelacion_po.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_cancelacion_po.md)).
- **Permiso:** ID `149` (`SCOPE_fija:po:cancel:approve`).
- **Predecesora:** `HU-FIJ-293`.

### 5.2 Evidencias Visuales Locales

![Modal de Validación Cancelación PO](assets/Mensaje%20de%20validación.png)
*Figura 1: Modal confirmatorio `mdlConfirmacionCancelacion` con botones `"Cerrar"` y `"Aceptar"`.*

![Modal de Confirmación Legacy](assets/Mensaje%20de%20confirmación.png)
*Figura 2: Modal legacy defectuoso sustituido por notificación Toast `MSG-FIJ-606` (`RN-FIJ-VR-014`).*

### 5.3 Enlaces a Entregables Hermanos en el Repositorio
- [HU-FIJ-294-funcional.md](HU-FIJ-294-funcional.md) — Especificación Funcional Detallada (10 Secciones).
- [HU-FIJ-294-funcional.html](HU-FIJ-294-funcional.html) — Visor Interactivo Funcional (Tailwind + Mermaid Pan & Zoom).
- [HU-FIJ-294-tecnica.md](HU-FIJ-294-tecnica.md) — Especificación Técnica SDD (Spring Boot 3 + ACID FOR UPDATE + LOG PO + Outbox MSK).
- [HU-FIJ-294-tecnica.html](HU-FIJ-294-tecnica.html) — Visor Interactivo Técnico en Dark Mode.
