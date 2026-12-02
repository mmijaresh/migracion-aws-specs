---
id: "HU-FIJ-294"
title: "Especificación Técnica: Aprobación Transaccional de Cancelación Definitiva de PO de Materiales con Asiento en LOG PO y Notificación TO BE"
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

# HU-FIJ-294 — Especificación Técnica: Aprobación Transaccional de Cancelación Definitiva de PO de Materiales con Asiento en LOG PO y Notificación TO BE

> **Módulo:** HubLean → Gestión VR → Bandeja Cancelación PO (`/cancelPO`)  
> **Flujo Origen:** `FL-FIJ-RT-CANCELPO`  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR)  
> **Target Cloud:** Spring Boot 3.3+ (Java 21 LTS) · Angular 18+ · Amazon Aurora PostgreSQL 16 (Writer) · Amazon MSK (Kafka) · AWS API Gateway  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-11-30  

---

## 1. Stack Tecnológico y Arquitectura Cloud Target

La aprobación definitiva de cancelación de PO de materiales se implementa como una transacción ACID estricta con bloqueo pesimista (`FOR UPDATE`) sobre Amazon Aurora PostgreSQL 16 Writer, combinada con el patrón **Transactional Outbox** hacia Amazon MSK para garantizar la liberación confiable de reservas en SAP ERP y almacenes logísticos:

```
[ Frontend: Angular 18+ (MatDialog / Signals / Toast TO-BE) ]
                                    │
                         HTTPS / TLS 1.3 (POST)
                                    ▼
                 [ AWS API Gateway (Route 53 + WAF v2) ]
                                    │
                  OAuth2 / JWT (SCOPE_fija:po:cancel:approve)
                                    ▼
         [ Microservicio Fija: Spring Boot 3.3.x (Java 21 LTS) ]
              ├── Controller: AprobacionCancelacionPoController
              ├── Security: GestorCancelApproveGuard (Permiso 149 / No EECC)
              ├── Service: AprobacionCancelacionPoService (@Transactional rollbackFor=Exception)
              │     ├── 1. Bloqueo Pesimista FOR UPDATE y Validación PRE_CANCELADO (MSG-FIJ-608)
              │     ├── 2. Mutación de Estado a CANCELADO en planobra_po
              │     ├── 3. Desafectación Presupuestal del Proyecto (RN-FIJ-054)
              │     ├── 4. Inserción Inmutable en LOG PO del ItemPlan (RN-FIJ-VR-013)
              │     └── 5. Registro Outbox -> Kafka MSK (Liberación Reservas SAP)
              └── Repository: PlanObraPoRepository, CancelacionRepository, LogPoRepository
                                    │
               ┌────────────────────┴────────────────────┐
               ▼                                         ▼
  [ Amazon Aurora PostgreSQL 16 (Writer) ]    [ Amazon MSK (Kafka) ]
  ├── planobra_po                             └── fija.po.cancelacion.aprobada
  ├── po_cancelacion_solicitud                    (Liberación Reservas SAP / Almacén)
  ├── log_po (Bitácora Inmutable)
  └── outbox_event
```

### Consideraciones Arquitecturales y Lineamientos CoE
- **Atomicidad y Prevención de Doble Ejecución:** El botón `btnAceptarCancelacion` se bloquea inmediatamente con `spnCancelacion` en Angular, mientras que el backend emplea `LockModeType.PESSIMISTIC_WRITE` (`SELECT ... FOR UPDATE`) para serializar peticiones concurrentes sobre el mismo `codigo_po`, devolviendo `409 Conflict` (`MSG-FIJ-608`) si la PO ya dejó el estado `PRE_CANCELADO`.
- **Integración Desacoplada SAP ERP (CoE Integración):** La liberación de reservas en SAP ERP se orquesta vía Outbox sobre Amazon MSK (`fija.po.cancelacion.aprobada`), evitando acoplamientos síncronos frágiles que bloqueen al gestor ante ventanas de mantenimiento de SAP.
- **Unidireccionalidad por Diseño (`RN-FIJ-VR-011`):** El microservicio expone únicamente `POST /aprobar-cancelacion`; no se implementan endpoints de rechazo ni de reactivación.

---

## 2. Seguridad, Autenticación y Matriz SoD / ABAC

| Perfil / Grupo | IDs de Perfil | Scope JWT Requerido | Permiso BD | Autorización `POST /aprobar-cancelacion` |
| :--- | :--- | :--- | :---: | :--- |
| Gestores PEX y Soporte TDP | `124`, `150`, `151`, `106`, `149`, `4` | `fija:po:cancel:approve` | `149` | **Permitido** (`custom:segmento == "FIJA"`) |
| Contratas Colaboradoras (EECC) | `127` | Bloqueado (SoD) | N/A | **Denegado:** HTTP `403 Forbidden` + `MSG-FIJ-602` |

---

## 3. Especificación de Endpoint REST (Contrato OpenAPI 3.0)

### 3.1 Aprobar Cancelación Definitiva de PO de Materiales
- **Método y Ruta:** `POST /api/v1/fija/po/{codigo_po}/aprobar-cancelacion`
- **Descripción:** Ejecuta la transición atómica de `PRE_CANCELADO` a `CANCELADO`, libera el compromiso financiero, inserta el registro en `LOG PO` y encola el evento de liberación de reservas en MSK.
- **Cabeceras Requeridas:**
  - `Authorization: Bearer <JWT_TOKEN>`
  - `X-Correlation-Id: <UUID>`

#### Respuesta Exitosa (`200 OK`)
```json
{
  "timestamp": "2026-11-30T20:09:00Z",
  "status": 200,
  "data": {
    "codigo_po": "2026-702300061",
    "itemplan": "26-9938563197",
    "estado_anterior": "PRE_CANCELADO",
    "estado_actual": "CANCELADO",
    "valor_material_liberado": 14850.75,
    "usuario_cancelacion": "MARIA TORRES",
    "fecha_cancelacion": "2026-11-30T20:09:00Z",
    "id_log_po": 884512,
    "codigo_mensaje": "MSG-FIJ-606",
    "mensaje": "Operación Exitosa: Se aprobó la cancelación de la PO 2026-702300061 (ItemPlan: 26-9938563197) correctamente."
  }
}
```

#### Respuesta de Conflicto por Concurrencia (`409 Conflict`)
```json
{
  "type": "https://api.telefonica.pe/errors/fija/po-estado-invalido",
  "title": "Conflicto de Estado de PO",
  "status": 409,
  "detail": "La orden no se encuentra en estado Pre-cancelado habilitado para confirmación.",
  "code": "MSG-FIJ-608",
  "codigo_po": "2026-702300061"
}
```

---

## 4. Esquema Relacional de Base de Datos (DDL PostgreSQL 16)

```sql
-- Esquema: fija_gestion_vr
CREATE SCHEMA IF NOT EXISTS fija_gestion_vr;

-- Bitácora Histórica Inmutable LOG PO del Detalle del ItemPlan (RN-FIJ-VR-013 / RN-FIJ-055)
CREATE TABLE IF NOT EXISTS fija_gestion_vr.log_po (
    id_log_po               BIGSERIAL PRIMARY KEY,
    codigo_po               VARCHAR(30) NOT NULL,
    itemplan                VARCHAR(30) NOT NULL,
    estado                  VARCHAR(30) NOT NULL,
    fecha_registro          TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    usuario_codigo          VARCHAR(60) NOT NULL,
    usuario_nombre          VARCHAR(150) NOT NULL,
    motivo                  VARCHAR(150),
    observacion             TEXT,
    valor_material_snapshot NUMERIC(14, 2),
    trace_id                VARCHAR(64)
);

CREATE INDEX IF NOT EXISTS idx_log_po_codigo_fecha
    ON fija_gestion_vr.log_po (codigo_po, fecha_registro ASC);

CREATE INDEX IF NOT EXISTS idx_log_po_itemplan
    ON fija_gestion_vr.log_po (itemplan, fecha_registro DESC);

-- Actualización de solicitud de pre-cancelación tras aprobación definitiva
ALTER TABLE fija_gestion_vr.po_cancelacion_solicitud
    ADD COLUMN IF NOT EXISTS usuario_aprobacion VARCHAR(100),
    ADD COLUMN IF NOT EXISTS fecha_aprobacion   TIMESTAMP WITH TIME ZONE;
```

---

## 5. Diagrama de Secuencia E2E (Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor TDP (Permiso 149)
    participant Angular as SPA Angular 18+ (MatDialog / Signals)
    participant APIGW as AWS API Gateway (WAF + JWT)
    participant Backend as Microservicio Fija (Spring Boot 3.3)
    participant Aurora as Aurora PostgreSQL 16 (Writer)
    participant Kafka as Amazon MSK / SAP ERP

    Note over Gestor, Kafka: 1. Confirmación en Modal de Advertencia
    Gestor->>Angular: Clic en btnAccionCancelar (fila PO 2026-702300061)
    Angular-->>Gestor: Abre mdlConfirmacionCancelacion (MSG-FIJ-604)
    alt Clic en Cerrar / X / ESC
        Gestor->>Angular: Aborta cancelación
        Angular-->>Gestor: Cierra modal sin llamar al backend
    else Clic en "Aceptar"
        Gestor->>Angular: Confirma cancelación definitiva
        Angular->>Angular: Deshabilita botones y activa spnCancelacion
        Angular->>APIGW: POST /api/v1/fija/po/2026-702300061/aprobar-cancelacion
        APIGW->>Backend: Validar JWT + SCOPE_fija:po:cancel:approve (No EECC)
        Backend->>Aurora: BEGIN TX -> SELECT estado_po FROM planobra_po WHERE codigo_po=? FOR UPDATE
        Aurora-->>Backend: Registro bloqueado con estado actual

        alt Estado != PRE_CANCELADO (Concurrencia)
            Backend->>Aurora: ROLLBACK
            Backend-->>Angular: 409 Conflict (MSG-FIJ-608)
            Angular-->>Gestor: Muestra tstNotificacionError y refresca grilla
        else Estado == PRE_CANCELADO
            Backend->>Aurora: UPDATE planobra_po SET estado_po='CANCELADO', fecha_cancelacion=NOW(), usuario_cancelacion=?
            Backend->>Aurora: UPDATE presupuesto_proyecto (Liberar VALOR MAT. - RN-FIJ-054)
            Backend->>Aurora: INSERT INTO log_po (estado='CANCELADO', usuario, motivo, observacion - RN-FIJ-VR-013)
            Backend->>Aurora: INSERT INTO outbox_event (topic='fija.po.cancelacion.aprobada')
            Aurora-->>Backend: COMMIT ACID
            Backend->>Kafka: Relay publica fija.po.cancelacion.aprobada (Libera reservas SAP)
            Backend-->>Angular: 200 OK (MSG-FIJ-606 + codigo_po + itemplan)
            Angular->>Angular: Cierra modal y remueve fila del DataStore sin recargar página
            Angular-->>Gestor: Despliega tstNotificacionExito (MSG-FIJ-606)
        end
    end
```

---

## 6. Contratos de Datos y DTOs (Java 21 Records / TypeScript Interfaces)

### 6.1 DTOs en Java 21 Records (Spring Boot 3.3.x)

```java
package com.telefonica.fija.gestionvr.application.dto;

import com.fasterxml.jackson.annotation.JsonProperty;
import java.math.BigDecimal;
import java.time.OffsetDateTime;

public final class AprobacionCancelacionPoDtos {

    public record AprobarCancelacionPoResponse(
        @JsonProperty("codigo_po") String codigoPo,
        @JsonProperty("itemplan") String itemplan,
        @JsonProperty("estado_anterior") String estadoAnterior,
        @JsonProperty("estado_actual") String estadoActual,
        @JsonProperty("valor_material_liberado") BigDecimal valorMaterialLiberado,
        @JsonProperty("usuario_cancelacion") String usuarioCancelacion,
        @JsonProperty("fecha_cancelacion") OffsetDateTime fechaCancelacion,
        @JsonProperty("id_log_po") Long idLogPo,
        @JsonProperty("codigo_mensaje") String codigoMensaje,
        @JsonProperty("mensaje") String mensaje
    ) {}

    public record PoCancelacionAprobadaEvent(
        @JsonProperty("codigo_po") String codigoPo,
        @JsonProperty("itemplan") String itemplan,
        @JsonProperty("vale_reserva") String valeReserva,
        @JsonProperty("valor_material_liberado") BigDecimal valorMaterialLiberado,
        @JsonProperty("usuario_autorizador") String usuarioAutorizador,
        @JsonProperty("fecha_cancelacion") OffsetDateTime fechaCancelacion
    ) {}
}
```

### 6.2 Interfaces TypeScript (Angular 18+)

```typescript
export interface ModalConfirmacionCancelacionInput {
  codigoPo: string;
  itemplan: string;
}

export interface AprobarCancelacionPoResponse {
  codigoPo: string;
  itemplan: string;
  estadoActual: string;
  valorMaterialLiberado: number;
  idLogPo: number;
  codigoMensaje: string;
  mensaje: string;
}
```

---

## 7. Manejo de Errores y Excepciones (RFC 7807 Problem Details)

| Código Error | HTTP Status | Mensaje / Regla | Causa y Resolución |
| :--- | :---: | :--- | :--- |
| `ERR_ACCESS_DENIED_CANCEL_APPROVE` | `403 Forbidden` | `MSG-FIJ-602` (`RN-GLO-002`) | Usuario sin scope `fija:po:cancel:approve` o rol EECC. |
| `ERR_PO_ESTADO_CONCURRENCIA` | `409 Conflict` | `MSG-FIJ-608` (`RN-FIJ-081`) | La PO dejó de estar en estado `PRE_CANCELADO` antes del bloqueo `FOR UPDATE`; refrescar grilla. |
| `ERR_PO_OBRA_LIQUIDADA` | `422 Unprocessable Entity` | `RN-FIJ-001` | La obra matriz pasó a estado liquidado; operación bloqueada. |
| `ERR_CANCELACION_TX_FALLIDA` | `500 Internal Server Error` | `MSG-FIJ-607` | Error de persistencia; rollback completo ejecutado. |

---

## 8. Métricas, Logging Estructurado y Trazabilidad (OpenTelemetry / CloudWatch)

### 8.1 Métricas Micrometer
- `fija.po.cancelacion.aprobadas.total`: Contador de POs canceladas definitivamente por zonal y área.
- `fija.po.cancelacion.valor_liberado_soles`: Medidor acumulado de monto presupuestal desafectado.
- `fija.po.cancelacion.conflictos_concurrencia.total`: Contador de rechazos `409 Conflict` (`MSG-FIJ-608`).

### 8.2 Formato de Log Estructurado JSON
```json
{
  "timestamp": "2026-11-30T20:09:00.415Z",
  "level": "INFO",
  "service": "ms-fija-gestion-vr",
  "trace_id": "5e4d3c2b1a098f7e",
  "span_id": "9080706050403020",
  "event": "PO_CANCELACION_DEFINITIVA_APROBADA",
  "codigo_po": "2026-702300061",
  "itemplan": "26-9938563197",
  "estado_anterior": "PRE_CANCELADO",
  "estado_nuevo": "CANCELADO",
  "valor_material_liberado": 14850.75,
  "id_log_po": 884512,
  "usuario_autorizador": "MARIA TORRES"
}
```

---

## 9. Componente Frontend Angular 18+ (Clean TypeScript)

```typescript
import { Component, Inject, signal } from '@angular/core';
import { MAT_DIALOG_DATA, MatDialogRef } from '@angular/material/dialog';
import { AprobarCancelacionPoResponse, ModalConfirmacionCancelacionInput } from './cancelacion-po.models';
import { CancelacionPoService } from './cancelacion-po.service';

@Component({
  selector: 'app-modal-confirmacion-cancelacion',
  standalone: true,
  templateUrl: './modal-confirmacion-cancelacion.component.html',
  styleUrls: ['./modal-confirmacion-cancelacion.component.scss']
})
export class ModalConfirmacionCancelacionComponent {

  readonly procesando = signal<boolean>(false);

  constructor(
    @Inject(MAT_DIALOG_DATA) readonly data: ModalConfirmacionCancelacionInput,
    private readonly dialogRef: MatDialogRef<ModalConfirmacionCancelacionComponent>,
    private readonly cancelacionService: CancelacionPoService
  ) {}

  onAceptar(): void {
    if (this.procesando()) return; // Prevención de doble envío
    this.procesando.set(true);

    this.cancelacionService.aprobarCancelacion(this.data.codigoPo).subscribe({
      next: (resp: AprobarCancelacionPoResponse) => {
        this.procesando.set(false);
        // Retorna resultado para remover fila reactivamente y desplegar Toast MSG-FIJ-606
        this.dialogRef.close({
          approved: true,
          codigoPo: resp.codigoPo,
          mensaje: resp.mensaje
        });
      },
      error: (err) => {
        this.procesando.set(false);
        const isConflict = err?.status === 409;
        const mensaje = isConflict
          ? 'La orden no se encuentra en estado Pre-cancelado habilitado para confirmación.' // MSG-FIJ-608
          : 'Error transaccional al cancelar la orden en base de datos. Se cancelaron los cambios.'; // MSG-FIJ-607
        this.dialogRef.close({
          approved: false,
          refreshGrid: isConflict,
          errorMessage: mensaje
        });
      }
    });
  }

  onCerrar(): void {
    if (this.procesando()) return;
    this.dialogRef.close({ approved: false });
  }
}
```

---

## 10. Estrategia de Pruebas Automatizadas (TDD)

### 10.1 Pruebas Unitarias e Integración Backend (JUnit 5 + Mockito + Testcontainers PostgreSQL)
- **`debeAprobarCancelacionLiberarPresupuestoYRegistrarLogPoAtomicamente`:** Valida estado `CANCELADO`, liberación de `valor_material`, asiento en `log_po` con motivo/observación y registro en `outbox_event` (`RN-FIJ-054`, `RN-FIJ-VR-013`).
- **`debeRetornar409YMsgFij608CuandoPoNoEstaPrecancelada`:** Simula cambio concurrente verificando rollback y `MSG-FIJ-608`.
- **`debeEjecutarRollbackCompletoAnteFalloEnLogPo`:** Verifica que un fallo en la inserción de bitácora revierta la mutación en `planobra_po` (`MSG-FIJ-607`).
- **`debeRetornar403ParaUsuarioContratistaEecc`:** Valida segregación SoD (`RN-GLO-002`).

### 10.2 Pruebas de Frontend (Jasmine / Karma)
- **`should remove approved row reactively and display MSG-FIJ-606 toast`:** Confirma remoción de fila en memoria y despliegue de notificación formal TO-BE sin recarga de página (`RN-FIJ-VR-014`).
- **`should close modal without calling backend when pressing Cerrar or ESC`:** Verifica descarte limpio sin alteraciones.
