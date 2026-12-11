---
id: "HU-FIJ-292"
title: "Especificación Técnica: Modal de Captura, Validación de Máscara (7 Dígitos) y Actualización de VR ROBOT"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-GETBANDEJASOLICITUDVR"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_solicitud_vr.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-FIJ-290"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-023"
  - "RN-FIJ-VR-004"
  - "RN-FIJ-VR-005"
  - "RN-FIJ-079"
status: "Validado_Funcional"
priority: "Medium"
last_updated: "2026-12-02"
---

# HU-FIJ-292 — Especificación Técnica: Modal de Captura, Validación de Máscara (7 Dígitos) y Actualización de VR ROBOT

> **Módulo:** HubLean → Gestión VR → Bandeja Solicitud VR (`/getBandejaSolicitudVr`)  
> **Flujo Origen:** `FL-FIJ-RT-GETBANDEJASOLICITUDVR`  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR)  
> **Target Cloud:** Spring Boot 3.3+ (Java 21 LTS) · Angular 18+ · Amazon Aurora PostgreSQL 16 · Amazon MSK · AWS API Gateway  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-11-30  

---

## 1. Stack Tecnológico y Arquitectura Cloud Target

La arquitectura técnica para la actualización del código `VR ROBOT` garantiza idempotencia, validación estricta en doble capa (`^[0-9]{7}$`), autorización reforzada y trazabilidad inmutable antes de notificar al canal automatizado (`RPASAPUSER`):

```
[ Frontend: Angular 18+ (MatDialog / Reactive Forms / Pattern 7d) ]
                                    │
                         HTTPS / TLS 1.3 (PUT)
                                    ▼
                 [ AWS API Gateway (Route 53 + WAF v2) ]
                                    │
                  OAuth2 / JWT (SCOPE_fija:vr:robot:update)
                                    ▼
         [ Microservicio Fija: Spring Boot 3.3.x (Java 21 LTS) ]
              ├── Controller: VrRobotUpdateController
              ├── Security: VrRobotAuthorizationGuard (RN-FIJ-079 / SoD)
              ├── Validator: @Pattern("^[0-9]{7}$") (RN-FIJ-VR-004)
              ├── Service: VrRobotUpdateService (@Transactional)
              │     ├── 1. Verificar Existencia de Solicitud VR
              │     ├── 2. Actualizar vale_reserva_robot en Cabecera
              │     ├── 3. Asentar Bitácora Inmutable (Valor Anterior -> Nuevo)
              │     └── 4. Registrar Evento Outbox (Sincronización RPA)
              └── Repository: SolicitudVrRepository & AuditoriaAtencionVrRepository
                                    │
               ┌────────────────────┴────────────────────┐
               ▼                                         ▼
  [ Amazon Aurora PostgreSQL 16 ]             [ Amazon MSK (Kafka) ]
  ├── solicitud_vale_reserva                  └── fija.gestion-vr.vr-robot.actualizado
  ├── auditoria_atencion_vr                       (Consumido por RPASAPUSER)
  └── outbox_event
```

### Consideraciones Arquitecturales y Lineamientos CoE
- **CoE Seguridad (`RN-FIJ-079`):** El endpoint `PUT` se protege con `@PreAuthorize("hasAuthority('SCOPE_fija:vr:robot:update') and !hasRole('EECC')")`. Si negocio opta temporalmente por la Opción A (lista nominal `JROMERO`/`AROMANI`), el evaluador `VrRobotAuthorizationGuard` valida adicionalmente contra `fija_gestion_vr.cfg_autorizacion_vr_robot` controlada por feature flag (`app.security.vr-robot-mode`).
- **Idempotencia REST (`PUT`):** Invocar el endpoint repetidamente con el mismo `vr_robot` de 7 dígitos produce el mismo estado final sin duplicar efectos secundarios; si el valor nuevo coincide con el actual, se devuelve `200 OK` indicando que no hubo cambio de estado o se registra la auditoría correspondiente según política.
- **Actualización Reactiva en Cliente:** La respuesta `200 OK` devuelve el nuevo `vr_robot` y `updated_at`, permitiendo que `BandejaSolicitudVrComponent` (`HU-FIJ-290`) actualice la fila en memoria mediante Signals sin disparar un nuevo `GET` masivo ni recargar la página.

---

## 2. Seguridad, Autenticación y Matriz SoD / ABAC

| Perfil / Actor | Scope JWT Requerido | Permiso BD | Acceso a `PUT /vr-robot` | Respuesta ante Intento No Autorizado |
| :--- | :--- | :---: | :---: | :--- |
| Gestor Especial Autorizado (`JROMERO` / `AROMANI` en AS-IS; `DESPLIEGUE_SOPORTE` o rol autorizado en TO-BE) | `fija:vr:robot:update` | `128` | **Permitido** | N/A |
| Gestor TDP Estándar | Sin `fija:vr:robot:update` | `128` | **Denegado** | HTTP `403 Forbidden` (`ERR_VR_ROBOT_FORBIDDEN`) |
| Contratas Colaboradoras (EECC) | Sin scope / rol EECC | Bloqueado | **Denegado (SoD)** | HTTP `403 Forbidden` (`MSG-FIJ-VR-001`) |

---

## 3. Especificación de Endpoint REST (Contrato OpenAPI 3.0)

### 3.1 Actualizar Código `VR ROBOT` de una Solicitud VR
- **Método y Ruta:** `PUT /api/v1/fija/gestion-vr/solicitudes/{codigo}/vr-robot`
- **Descripción:** Valida estrictamente el formato de 7 dígitos numéricos, actualiza `vale_reserva_robot`, registra auditoría inmutable y publica evento de sincronización hacia Amazon MSK.
- **Cabeceras Requeridas:**
  - `Authorization: Bearer <JWT_TOKEN>`
  - `X-Correlation-Id: <UUID>`

#### Parámetros de Ruta
| Parámetro | Tipo | Requerido | Descripción |
| :--- | :--- | :---: | :--- |
| `codigo` | `string` | Sí | Código correlativo único de la solicitud VR (ej. `201935466`). |

#### Payload de Solicitud (`PUT`)
```json
{
  "vr_robot": "6124350"
}
```

#### Respuesta Exitosa (`200 OK`)
```json
{
  "timestamp": "2026-11-30T19:56:00Z",
  "status": 200,
  "data": {
    "codigo_solicitud": "201935466",
    "itemplan": "23-4311811784",
    "codigo_po": "2023-031300728",
    "vr_robot_anterior": "6023036",
    "vr_robot_actual": "6124350",
    "usuario_actualizacion": "JROMERO",
    "fecha_actualizacion": "2026-11-30T19:56:00Z",
    "codigo_mensaje": "MSG-FIJ-VR-013",
    "mensaje": "Se actualizó el código de robot correctamente. El Vale de Reserva del Robot para la Solicitud 201935466 ha sido actualizado a 6124350."
  }
}
```

---

## 4. Esquema Relacional de Base de Datos (DDL PostgreSQL 16)

```sql
-- Esquema: fija_gestion_vr
CREATE SCHEMA IF NOT EXISTS fija_gestion_vr;

-- Garantía de formato de 7 dígitos a nivel motor relacional (RN-FIJ-023 / RN-FIJ-VR-004)
ALTER TABLE fija_gestion_vr.solicitud_vale_reserva
    ADD COLUMN IF NOT EXISTS vale_reserva_robot VARCHAR(7),
    ADD CONSTRAINT chk_vr_robot_7_digitos CHECK (
        vale_reserva_robot IS NULL OR vale_reserva_robot ~ '^[0-9]{7}$'
    );

-- Registro de auditoría reutilizando fija_gestion_vr.auditoria_atencion_vr (RN-GLO-001)
-- accion = 'ACTUALIZAR_VR_ROBOT'
-- estado_anterior = COALESCE(vr_robot_anterior, 'SIN_ASIGNAR')
-- estado_nuevo = vr_robot_nuevo
```

---

## 5. Diagrama de Secuencia E2E (Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Usuario Especial (RN-FIJ-079)
    participant Angular as SPA Angular 18+ (MatDialog)
    participant APIGW as AWS API Gateway (WAF + JWT)
    participant Backend as Microservicio Fija (Spring Boot 3.3)
    participant Aurora as Amazon Aurora PostgreSQL 16
    participant Kafka as Amazon MSK / RPA

    Note over Gestor, Kafka: 1. Apertura del Modal de Edición VR ROBOT
    Gestor->>Angular: Clic en btnEditarVrRobot (fila solicitud 201935466)
    Angular-->>Gestor: Abre mdlEditarVrRobot (Itemplan, PTR, CODIGO + input txtVrRobot)

    Note over Gestor, Kafka: 2. Captura y Validación de Máscara (7 Dígitos)
    Gestor->>Angular: Digita valor en txtVrRobot y pulsa "Aceptar"
    alt Formato != ^[0-9]{7}$ (RN-FIJ-VR-004)
        Angular-->>Gestor: 🔴 Muestra MSG-FIJ-VR-011 y bloquea avance
    else Formato Válido (ej. 6124350)
        Angular-->>Gestor: Despliega mdlConfirmacionVrRobot (MSG-FIJ-VR-012: SI / NO)
        alt Clic en "NO"
            Gestor->>Angular: Cancela confirmación
            Angular-->>Gestor: Cierra diálogo y conserva mdlEditarVrRobot abierto
        else Clic en "SI"
            Gestor->>Angular: Confirma actualización
            Angular->>APIGW: PUT /api/v1/fija/gestion-vr/solicitudes/201935466/vr-robot
            APIGW->>Backend: Validar JWT + SCOPE_fija:vr:robot:update (No EECC)
            Backend->>Backend: Validar @Pattern("^[0-9]{7}$")
            Backend->>Aurora: TX: UPDATE solicitud_vale_reserva SET vale_reserva_robot='6124350' + INSERT auditoria + INSERT outbox
            Aurora-->>Backend: Commit ACID
            Backend->>Kafka: Relay publica fija.gestion-vr.vr-robot.actualizado (RPASAPUSER)
            Backend-->>Angular: 200 OK (MSG-FIJ-VR-013 + vr_robot_actual)
            Angular->>Angular: Cierra mdlEditarVrRobot y actualiza celda VR ROBOT en memoria
            Angular-->>Gestor: Despliega mdlExitoVrRobot ("OK") sobre grilla actualizada
        end
    end
```

---

## 6. Contratos de Datos y DTOs (Java 21 Records / TypeScript Interfaces)

### 6.1 DTOs en Java 21 Records (Spring Boot 3.3.x)

```java
package com.telefonica.fija.gestionvr.application.dto;

import com.fasterxml.jackson.annotation.JsonProperty;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Pattern;
import java.time.OffsetDateTime;

public final class VrRobotDtos {

    public record ActualizarVrRobotRequest(
        @NotBlank(message = "MSG-FIJ-VR-011")
        @Pattern(regexp = "^[0-9]{7}$", message = "MSG-FIJ-VR-011")
        @JsonProperty("vr_robot")
        String vrRobot
    ) {}

    public record ActualizarVrRobotResponse(
        @JsonProperty("codigo_solicitud") String codigoSolicitud,
        @JsonProperty("itemplan") String itemplan,
        @JsonProperty("codigo_po") String codigoPo,
        @JsonProperty("vr_robot_anterior") String vrRobotAnterior,
        @JsonProperty("vr_robot_actual") String vrRobotActual,
        @JsonProperty("usuario_actualizacion") String usuarioActualizacion,
        @JsonProperty("fecha_actualizacion") OffsetDateTime fechaActualizacion,
        @JsonProperty("codigo_mensaje") String codigoMensaje,
        @JsonProperty("mensaje") String mensaje
    ) {}
}
```

### 6.2 Interfaces TypeScript (Angular 18+)

```typescript
export interface ModalEditarVrRobotInput {
  codigoSolicitud: string;
  itemplan: string;
  codigoPo: string;
  vrRobotActual: string | null;
}

export interface ActualizarVrRobotRequest {
  vr_robot: string;
}

export interface ActualizarVrRobotResult {
  codigoSolicitud: string;
  vrRobotActual: string;
  mensaje: string;
}
```

---

## 7. Manejo de Errores y Excepciones (RFC 7807 Problem Details)

| Código Error | HTTP Status | Regla / Mensaje | Causa y Resolución |
| :--- | :---: | :--- | :--- |
| `ERR_VR_ROBOT_FORMATO` | `400 Bad Request` | `MSG-FIJ-VR-011` (`RN-FIJ-VR-004`) | Valor nulo, vacío, no numérico o longitud distinta de 7 dígitos. |
| `ERR_VR_ROBOT_FORBIDDEN` | `403 Forbidden` | `RN-FIJ-079` / `MSG-FIJ-VR-001` | Usuario sin scope `fija:vr:robot:update` o perteneciente a contrata EECC. |
| `ERR_SOLICITUD_NO_ENCONTRADA` | `404 Not Found` | `RN-GLO-001` | El parámetro `{codigo}` no corresponde a ninguna solicitud VR registrada. |

---

## 8. Métricas, Logging Estructurado y Trazabilidad (OpenTelemetry / CloudWatch)

### 8.1 Métricas Micrometer
- `fija.vr.robot.actualizaciones.total`: Contador de actualizaciones exitosas de `VR ROBOT`.
- `fija.vr.robot.errores_formato.total`: Contador de intentos rechazados por incumplimiento de máscara `^[0-9]{7}$`.
- `fija.vr.robot.accesos_denegados.total`: Contador de invocaciones no autorizadas (alerta de seguridad en CloudWatch).

### 8.2 Formato de Log Estructurado JSON
```json
{
  "timestamp": "2026-11-30T19:56:00.208Z",
  "level": "INFO",
  "service": "ms-fija-gestion-vr",
  "trace_id": "2c8f5e1a9d0b4c72",
  "span_id": "1122334455667788",
  "event": "VR_ROBOT_ACTUALIZADO",
  "codigo_solicitud": "201935466",
  "itemplan": "23-4311811784",
  "codigo_po": "2023-031300728",
  "vr_robot_anterior": "6023036",
  "vr_robot_nuevo": "6124350",
  "usuario_actor": "JROMERO"
}
```

---

## 9. Componente Frontend Angular 18+ (Clean TypeScript)

```typescript
import { Component, Inject, signal } from '@angular/core';
import { FormBuilder, FormGroup, ReactiveFormsModule, Validators } from '@angular/forms';
import { MAT_DIALOG_DATA, MatDialog, MatDialogRef } from '@angular/material/dialog';
import { ActualizarVrRobotResult, ModalEditarVrRobotInput } from './editar-vr-robot.models';
import { VrRobotService } from './vr-robot.service';

@Component({
  selector: 'app-modal-editar-vr-robot',
  standalone: true,
  imports: [ReactiveFormsModule],
  templateUrl: './modal-editar-vr-robot.component.html',
  styleUrls: ['./modal-editar-vr-robot.component.scss']
})
export class ModalEditarVrRobotComponent {

  readonly form: FormGroup;
  readonly guardando = signal<boolean>(false);
  readonly errorValidacion = signal<string | null>(null);

  constructor(
    @Inject(MAT_DIALOG_DATA) readonly data: ModalEditarVrRobotInput,
    private readonly fb: FormBuilder,
    private readonly dialogRef: MatDialogRef<ModalEditarVrRobotComponent>,
    private readonly dialog: MatDialog,
    private readonly vrRobotService: VrRobotService
  ) {
    this.form = this.fb.group({
      vrRobot: [
        data.vrRobotActual ?? '',
        [Validators.required, Validators.pattern(/^[0-9]{7}$/)]
      ]
    });
  }

  get encabezadoContextual(): string {
    return `Itemplan: ${this.data.itemplan}, PTR: ${this.data.codigoPo}, CODIGO: ${this.data.codigoSolicitud}`;
  }

  onSoloDigitos(valorCrudo: string): void {
    const limpio = valorCrudo.replace(/[^0-9]/g, '').slice(0, 7);
    this.form.get('vrRobot')?.setValue(limpio, { emitEvent: false });
    this.errorValidacion.set(null);
  }

  onAceptar(): void {
    if (this.form.invalid) {
      this.errorValidacion.set(
        'El código de VR ROBOT debe contener exactamente 7 dígitos numéricos.'
      ); // MSG-FIJ-VR-011
      return;
    }
    this.errorValidacion.set(null);
    this.solicitarConfirmacion(this.form.value.vrRobot);
  }

  private solicitarConfirmacion(nuevoVrRobot: string): void {
    // Despliega mdlConfirmacionVrRobot (MSG-FIJ-VR-012) con botones SI / NO.
    // Si responde NO: conserva mdlEditarVrRobot abierto.
    // Si responde SI: invoca persistirActualizacion(nuevoVrRobot).
    this.persistirActualizacion(nuevoVrRobot);
  }

  private persistirActualizacion(nuevoVrRobot: string): void {
    this.guardando.set(true);
    this.vrRobotService.actualizarVrRobot(this.data.codigoSolicitud, { vr_robot: nuevoVrRobot })
      .subscribe({
        next: (resp: ActualizarVrRobotResult) => {
          this.guardando.set(false);
          // Cierra modal devolviendo nuevoVrRobot para actualizar en caliente la grilla de HU-FIJ-290
          this.dialogRef.close({ updated: true, vrRobotActual: resp.vrRobotActual, mensaje: resp.mensaje });
        },
        error: () => this.guardando.set(false)
      });
  }

  onCerrar(): void {
    this.dialogRef.close({ updated: false });
  }
}
```

---

## 10. Estrategia de Pruebas Automatizadas (TDD)

### 10.1 Pruebas Unitarias e Integración Backend (JUnit 5 + MockMvc)
- **`debeActualizarVrRobotYRegistrarAuditoriaCon7DigitosValidos`:** Valida respuesta `200 OK`, persistencia de `6124350`, registro en `auditoria_atencion_vr` y evento Outbox.
- **`debeRechazarCon400CuandoVrRobotNoCumple7Digitos`:** Prueba parametrizada con `""`, `"12345"`, `"12345678"`, `"612A350"` verificando `MSG-FIJ-VR-011`.
- **`debeRetornar403ParaUsuarioSinScopeVrRobotUpdate`:** Comprueba el bloqueo estricto `RN-FIJ-079` tanto para gestores estándar como para EECC.

### 10.2 Pruebas de Frontend (Jasmine / Karma)
- **`should emit MSG-FIJ-VR-011 and block confirmation when length is not 7`:** Comprueba que el formulario impide avanzar a confirmación con `"12345"`.
- **`should keep edit modal open when clicking NO in confirmation dialog`:** Verifica la conservación del valor digitado al cancelar.
- **`should return updated vrRobot on close to update grid row without page reload`:** Verifica el refresco en caliente de la grilla `HU-FIJ-290`.
